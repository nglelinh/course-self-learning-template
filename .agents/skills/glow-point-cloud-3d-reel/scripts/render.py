#!/usr/bin/env python3
"""Glowing point-cloud 3D math reel in a letterboxed vertical frame.
Example scene: modulus of f(z) = (z^2 - 1)/(z^2 + 1), with a closed contour
of winding number 1 around the pole z = i.
Copy this script into a course's working directory and adapt the surface and labels."""
import argparse, math, os, sys
import shutil, subprocess, tempfile, unicodedata
from functools import lru_cache
from pathlib import Path
import numpy as np
import moderngl
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FPS = 30
DUR = 12.0
BAND_TOP, BAND_BOT = 448, 1470
BW, BH = W, BAND_BOT - BAND_TOP


FONT_OVERRIDE = None
MONO_OVERRIDE = None
GL_BACKEND = None

VIETNAMESE = "".join(sorted(set(
    unicodedata.normalize("NFC", base + tone)
    for base in "aAăĂâÂeEêÊiIoOôÔơƠuUyY"
    for tone in ("", "\u0301", "\u0300", "\u0309", "\u0303", "\u0323")
))) + "đĐ"
MATH_GLYPHS = "πγ²−…"


def create_gl_context():
    """Open a standalone OpenGL 3.3+ context without requiring a window."""
    system = sys.platform
    backend = GL_BACKEND or os.environ.get("REEL_GL_BACKEND")
    if backend:
        candidates = [backend]
    elif system == "darwin":
        candidates = [None]  # EGL and OSMesa are not the native macOS backends.
    elif system.startswith("linux"):
        if os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"):
            candidates = [None, "egl", "osmesa", "x11"]
        else:
            candidates = ["egl", "osmesa", None, "x11"]
    else:
        candidates = [None]
    errors = []
    for candidate in candidates:
        try:
            kwargs = {"require": 330}
            if candidate and candidate != "default":
                kwargs["backend"] = candidate
            return moderngl.create_standalone_context(**kwargs)
        except Exception as exc:
            errors.append(f"{candidate or 'default'}: {exc}")
    raise RuntimeError(
        "Could not create an OpenGL 3.3 context. "
        + "; ".join(errors)
        + ". On headless Linux install libEGL (for example libegl1 and libgl1-mesa-dri)."
    )


def _glyph(f, ch):
    mask = f.getmask(ch, mode="L")
    return mask.size, bytes(mask)


def _supports(f, chars):
    missing = _glyph(f, "\U0010ffff")
    for ch in chars:
        if ch.isspace():
            continue
        g = _glyph(f, ch)
        if g == missing or g[0] == (0, 0):
            return False
    return True


@lru_cache(maxsize=1)
def _font_index():
    entries = []
    seen = set()

    def add(path, family="", style=""):
        path = str(path)
        if path in seen or not os.path.isfile(path):
            return
        seen.add(path)
        entries.append((path, family, style))

    if shutil.which("fc-list"):
        try:
            output = subprocess.check_output(
                ["fc-list", "--format", "%{file}\t%{family}\t%{style}\n"],
                text=True, stderr=subprocess.DEVNULL,
            )
            for line in output.splitlines():
                parts = line.split("\t")
                if len(parts) >= 3:
                    add(parts[0], parts[1], parts[2])
        except (OSError, subprocess.SubprocessError):
            pass

    home = Path.home()
    roots = [
        Path("/System/Library/Fonts"),
        Path("/Library/Fonts"),
        home / "Library/Fonts",
        home / ".local/share/fonts",
        home / ".fonts",
        Path("/usr/local/share/fonts"),
        Path("/usr/share/fonts"),
        Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts",
    ]
    for root in roots:
        if root.is_dir():
            for path in root.rglob("*"):
                if path.suffix.lower() in (".ttf", ".otf", ".ttc") and str(path) not in seen:
                    add(path, path.stem, path.stem)
    return entries


def _family_rank(entry, mono):
    path, family, style = entry
    families = [x.strip().lower() for x in family.split(",")]
    stem = Path(path).stem.lower()
    aliases = (
        [
            ("dejavu sans mono", ("dejavusansmono",)),
            ("noto sans mono", ("notosansmono",)),
            ("liberation mono", ("liberationmono",)),
            ("menlo", ("menlo",)),
            ("sf mono", ("sfnsmono",)),
            ("courier new", ("courier new",)),
            ("inter", ("inter",)),
            ("dejavu sans", ("dejavusans",)),
            ("arial", ("arial",)),
        ]
        if mono else
        [
            ("inter", ("inter",)),
            ("be vietnam pro", ("bevietnampro", "be vietnam pro")),
            ("noto sans", ("notosans",)),
            ("dejavu sans", ("dejavusans",)),
            ("liberation sans", ("liberationsans",)),
            ("arial", ("arial",)),
            ("sf pro", ("sfns",)),
            ("helvetica", ("helvetica",)),
            ("verdana", ("verdana",)),
            ("tahoma", ("tahoma",)),
        ]
    )
    desc = (style + " " + stem).lower()
    if "italic" in desc or "oblique" in desc:
        return None
    for rank, (name, prefixes) in enumerate(aliases):
        if name in families:
            return rank
        # macOS has no fontconfig by default, so identify files by name.
        if family == Path(path).stem:
            for prefix in prefixes:
                if stem == prefix or stem.startswith(prefix + "-") or stem.startswith(prefix + "[") or (
                    stem.startswith(prefix + " ") and
                    stem[len(prefix) + 1:] in ("bold", "black", "regular", "semibold", "medium")
                ):
                    return rank
    return None


@lru_cache(maxsize=None)
def find_font(weight=400, mono=False):
    override = (MONO_OVERRIDE or os.environ.get("REEL_MONO_FONT")) if mono else (
        FONT_OVERRIDE or os.environ.get("REEL_FONT")
    )
    chars = VIETNAMESE + MATH_GLYPHS
    if override:
        path = str(Path(override).expanduser())
        f = ImageFont.truetype(path, 32)
        if not _supports(f, chars):
            raise RuntimeError(f"Font lacks some Vietnamese or math glyphs: {path}")
        return path

    candidates = []
    for entry in _font_index():
        rank = _family_rank(entry, mono)
        if rank is None:
            continue
        path, family, style = entry
        desc = (style + " " + Path(path).stem).lower()
        variable = any(k in desc for k in ("variable", "[", "sfns"))
        if "black" in desc or "heavy" in desc:
            fw = 900
        elif "extrabold" in desc or "extra bold" in desc:
            fw = 800
        elif "semibold" in desc or "semi bold" in desc:
            fw = 600
        elif "bold" in desc:
            fw = 700
        elif "medium" in desc:
            fw = 500
        elif "extralight" in desc or "thin" in desc:
            fw = 200
        elif "light" in desc:
            fw = 300
        else:
            fw = 400
        # Keep one family for all weights where possible.
        distance = 0 if variable else abs(fw - weight)
        candidates.append((rank, distance, path))
    for _, _, path in sorted(set(candidates)):
        try:
            f = ImageFont.truetype(path, 32)
            if _supports(f, chars):
                return path
        except OSError:
            continue
    raise RuntimeError(
        "No font with Vietnamese diacritics and math symbols was found. "
        "Install Inter, Noto Sans or DejaVu Sans, or pass --font myfont.ttf."
    )


@lru_cache(maxsize=64)
def font(weight, size):
    return _load_font(find_font(weight, False), weight, size)


def _load_font(path, weight, size):
    f = ImageFont.truetype(path, size)
    try:
        axes = f.get_variation_axes()
    except (AttributeError, OSError):
        axes = []
    if axes:
        values = []
        for axis in axes:
            name = axis["name"]
            if isinstance(name, bytes):
                name = name.decode("utf-8", "replace")
            value = axis["default"]
            if name.lower() in ("weight", "wght"):
                value = weight
            elif name.lower() in ("optical size", "opsz"):
                value = size
            values.append(max(axis["minimum"], min(axis["maximum"], value)))
        f.set_variation_by_axes(values)
    return f


def mono_font(size):
    return _load_font(find_font(400, True), 400, size)


def parse_args(default_crf):
    global FONT_OVERRIDE, MONO_OVERRIDE, GL_BACKEND
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-o", "--output", required=True, help="Output .mp4 (silent video) or .png (one still).")
    ap.add_argument("--time", type=float, default=None, help="Time in seconds for a PNG still (default: last frame).")
    ap.add_argument("--crf", type=int, default=default_crf, help=f"H.264 quality, 0-51 (default: {default_crf}).")
    ap.add_argument("--font", help="Override the sans-serif font file.")
    ap.add_argument("--mono-font", help="Override the monospace font file.")
    ap.add_argument("--gl-backend", choices=["default", "egl", "osmesa", "x11"], help="Override automatic OpenGL backend selection.")
    args = ap.parse_args()
    output = Path(args.output).expanduser().resolve()
    suffix = output.suffix.lower()
    if suffix not in (".mp4", ".png"):
        ap.error("--output must end in .mp4 or .png")
    if args.time is not None:
        if suffix != ".png":
            ap.error("--time is only valid with a .png output")
        if not math.isfinite(args.time) or not (0 <= args.time < DUR):
            ap.error(f"--time must be >= 0 and < {DUR}")
    if not 0 <= args.crf <= 51:
        ap.error("--crf must be between 0 and 51")
    if suffix == ".mp4" and not shutil.which("ffmpeg"):
        ap.error("ffmpeg was not found on PATH")
    FONT_OVERRIDE, MONO_OVERRIDE, GL_BACKEND = args.font, args.mono_font, args.gl_backend
    find_font(400)
    output.parent.mkdir(parents=True, exist_ok=True)
    nfr = int(DUR * FPS)
    still = suffix == ".png"
    frame = nfr - 1 if args.time is None else min(nfr - 1, int(round(args.time * FPS)))
    return args, output, nfr, ([frame] if still else range(nfr))


class Output:
    """Save a single PNG or stream RGB frames directly into a silent H.264 MP4."""
    def __init__(self, output, crf):
        self.path = output
        self.crf = crf
        self.proc = None
        self.temp = None

    def __enter__(self):
        if self.path.suffix.lower() == ".mp4":
            fd, name = tempfile.mkstemp(prefix=".reel-", suffix=".mp4", dir=str(self.path.parent))
            os.close(fd)
            self.temp = Path(name)
            cmd = [
                "ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an",
                "-c:v", "libx264", "-preset", "slow", "-pix_fmt", "yuv420p",
                "-crf", str(self.crf), "-movflags", "+faststart", str(self.temp),
            ]
            try:
                self.proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
            except Exception:
                self.temp.unlink(missing_ok=True)
                raise
        return self

    def write(self, img):
        if self.proc is None:
            img.save(self.path, format="PNG")
        else:
            self.proc.stdin.write(img.convert("RGB").tobytes())

    def __exit__(self, exc_type, exc, tb):
        if self.proc is None:
            if exc_type is None:
                print(self.path)
            return False
        try:
            if exc_type is not None:
                self.proc.kill()
                self.proc.wait()
            else:
                try:
                    self.proc.stdin.close()
                except BrokenPipeError:
                    pass
                if self.proc.wait() != 0:
                    raise RuntimeError("ffmpeg failed to encode the video")
                os.chmod(str(self.temp), 0o644)
                os.replace(str(self.temp), str(self.path))
                print(self.path)
        finally:
            if self.proc.stdin and not self.proc.stdin.closed:
                try:
                    self.proc.stdin.close()
                except BrokenPipeError:
                    pass
            if self.temp and self.temp.exists():
                self.temp.unlink()
        return False


def hx(s):
    s = s.lstrip('#'); return np.array([int(s[i:i+2], 16) / 255 for i in (0, 2, 4)])

def norm(v):
    v = np.asarray(v, float); return v / np.linalg.norm(v)

def look_at(eye, target, fov_deg, aspect):
    eye = np.asarray(eye, float); target = np.asarray(target, float)
    f = norm(target - eye)
    r = norm(np.cross(f, [0, 0, 1.0])); u = np.cross(r, f)
    V = np.eye(4); V[0, :3] = r; V[1, :3] = u; V[2, :3] = -f
    V[:3, 3] = -V[:3, :3] @ eye
    t = 1 / math.tan(math.radians(fov_deg) / 2); zn, zf = 0.05, 200
    P = np.zeros((4, 4)); P[0, 0] = t / aspect; P[1, 1] = t
    P[2, 2] = (zf + zn) / (zn - zf); P[2, 3] = 2 * zf * zn / (zn - zf); P[3, 2] = -1
    return P @ V

PVS = """
#version 330
uniform mat4 mvp; uniform float psize; uniform float pscale;
in vec3 in_pos; in vec3 in_c; in float in_a; in float in_o;
out vec3 v_c; out float v_a; out float v_o;
void main(){ gl_Position = mvp*vec4(in_pos,1.0); v_c=in_c; v_a=in_a; v_o=in_o;
  gl_PointSize = clamp(psize * pscale / max(gl_Position.w, 0.05), 1.0, 90.0); }
"""
PFS = """
#version 330
uniform float reveal; uniform float soft;
in vec3 v_c; in float v_a; in float v_o; out vec4 frag;
void main(){
  if (v_o > reveal) discard;
  float edge = smoothstep(reveal - 0.05, reveal, v_o);
  vec2 d = gl_PointCoord - 0.5; float r = length(d)*2.0; if (r > 1.0) discard;
  float g = exp(-r*r*soft);
  vec3 c = v_c * (1.0 + 2.5 * edge);
  frag = vec4(c * g * v_a, 1.0);
}
"""
LVS = """
#version 330
uniform mat4 mvp; in vec3 in_pos; in vec3 in_c; in float in_a; out vec3 v_c; out float v_a;
void main(){ gl_Position = mvp*vec4(in_pos,1.0); v_c=in_c; v_a=in_a; }
"""
LFS = """
#version 330
in vec3 v_c; in float v_a; out vec4 frag; void main(){ frag = vec4(v_c*v_a, 1.0); }
"""
MVS = """
#version 330
uniform mat4 mvp;
in vec3 in_pos; in vec3 in_n; in vec3 in_c;
out vec3 v_n; out vec3 v_c; out vec3 v_p;
void main(){ gl_Position = mvp*vec4(in_pos,1.0); v_n=in_n; v_c=in_c; v_p=in_pos; }
"""
MFS = """
#version 330
uniform vec3 eye; uniform float glow;
in vec3 v_n; in vec3 v_c; in vec3 v_p; out vec4 frag;
void main(){
  vec3 n = normalize(v_n); vec3 v = normalize(eye - v_p);
  float d = max(dot(n, normalize(vec3(-0.3,-0.5,1.0))), 0.0);
  float rim = pow(1.0 - abs(dot(n, v)), 2.0);
  vec3 c = v_c * (0.55 + 0.6*d) + vec3(0.6, 0.95, 1.0) * rim * 0.8;
  frag = vec4(c * glow, 1.0);
}
"""

# ---------------- math ----------------
RX, RY = 3.2, 2.3
HCAP = 2.6
HS = 0.62
def fval(x, y):
    z = x + 1j * y
    return (z * z - 1) / (z * z + 1)

def height(x, y):
    return np.minimum(np.abs(fval(x, y)), HCAP) * HS

STOPS = [(0.00, '0a2a8c'), (0.22, '1256d8'), (0.45, '12b8ee'), (0.66, '2ff0d8'),
         (0.82, '8cf25a'), (0.93, 'ffc23a'), (1.00, 'ff4a2a')]
def palette(t):
    t = np.clip(t, 0, 1)
    out = np.zeros(t.shape + (3,))
    for (t0, c0), (t1, c1) in zip(STOPS[:-1], STOPS[1:]):
        m = (t >= t0) & (t <= t1)
        u = ((t - t0) / (t1 - t0))[m][:, None]
        out[m] = hx(c0) * (1 - u) + hx(c1) * u
    return out

def build_surface(n=1100000, seed=5):
    rng = np.random.default_rng(seed)
    x = rng.uniform(-RX, RX, n); y = rng.uniform(-RY, RY, n)
    m = np.abs(fval(x, y))
    z = np.minimum(m, HCAP) * HS
    t = np.clip(np.log1p(m) / np.log1p(HCAP * 1.6), 0, 1)
    cols = palette(t)
    a = 1.25 + 0.7 * t
    # scan order: sweep across the surface along increasing real part
    o = (x + RX) / (2 * RX)
    return np.hstack([np.stack([x, y, z], 1), cols, a[:, None], o[:, None]]).astype(np.float32)

def build_floor(step=0.16):
    xs = np.arange(-RX, RX + 1e-6, step); ys = np.arange(-RY, RY + 1e-6, step)
    X, Y = np.meshgrid(xs, ys)
    X = X.ravel(); Y = Y.ravel()
    z = np.full_like(X, -0.55)
    cols = np.tile(hx('2a86ff'), (len(X), 1))
    a = np.full(len(X), 1.5)
    o = (X + RX) / (2 * RX)
    return np.hstack([np.stack([X, Y, z], 1), cols, a[:, None], o[:, None]]).astype(np.float32)

def build_grid():
    segs = []
    g = hx('2a6fd0')
    zf = -0.56
    for k in np.arange(-3.0, 3.01, 0.5):
        segs.append(([k, -RY, zf], [k, RY, zf]))
    for k in np.arange(-2.0, 2.01, 0.5):
        segs.append(([-RX, k, zf], [RX, k, zf]))
    arr = []
    for a, b in segs:
        arr.append([*a, *g, 0.35]); arr.append([*b, *g, 0.35])
    # border
    b = hx('2a7fe0')
    corners = [(-RX, -RY), (RX, -RY), (RX, RY), (-RX, RY)]
    for i in range(4):
        p, q = corners[i], corners[(i + 1) % 4]
        arr.append([p[0], p[1], zf, *b, 0.8]); arr.append([q[0], q[1], zf, *b, 0.8])
    return np.array(arr, np.float32)

POLE = (0.0, 1.0)
RC = 0.62
def contour(u_from, u_to, n=None):
    """Points on the circle of radius RC around z = i, lifted just above the surface."""
    if n is None:
        n = max(2, int(1400 * abs(u_to - u_from)) + 2)
    s = np.linspace(u_from, u_to, n)
    th = 2 * math.pi * s - math.pi / 2   # start at the bottom of the circle
    x = POLE[0] + RC * np.cos(th); y = POLE[1] + RC * np.sin(th)
    z = height(x, y) + 0.07
    return np.stack([x, y, z], 1), th

def craft_mesh():
    """Small stylized craft: elongated body, two wings, tail fin. Local frame: +x forward."""
    parts = []
    def add_tri(p, q, r, col):
        n = norm(np.cross(np.subtract(q, p), np.subtract(r, p)))
        for v in (p, q, r):
            parts.append([*v, *n, *col])
    body = hx('e8fbff'); wing = hx('38d8f0'); fin = hx('ff9a3a')
    # octahedral body
    nose = np.array([0.30, 0, 0]); tail = np.array([-0.26, 0, 0])
    ring = [np.array([0, 0.075, 0]), np.array([0, 0, 0.06]), np.array([0, -0.075, 0]), np.array([0, 0, -0.06])]
    for k in range(4):
        a, b = ring[k], ring[(k + 1) % 4]
        add_tri(nose, a, b, body); add_tri(tail, b, a, body)
    # wings
    for s in (-1, 1):
        r0 = np.array([0.06, s * 0.05, 0]); r1 = np.array([-0.16, s * 0.05, 0])
        tip = np.array([-0.12, s * 0.36, 0.0]); tip2 = np.array([-0.22, s * 0.34, 0])
        add_tri(r0, tip, r1, wing); add_tri(r1, tip, tip2, wing)
    # tail fin
    add_tri(np.array([-0.12, 0, 0.02]), np.array([-0.27, 0, 0.17]), np.array([-0.26, 0, 0.02]), fin)
    return np.array(parts, np.float32)

def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)

def progress(t):
    """Fraction of the contour drawn."""
    if t < 2.2: return 0.0
    if t > 10.2: return 1.0
    return ease((t - 2.2) / 8.0)

def camera_at(t, mp, mdir):
    """Returns eye, target, fov. Three shots with cuts at 4.0 s and 8.2 s."""
    if t < 4.0:
        u = t / 4.0
        az = math.radians(-118 + 34 * u)
        el = math.radians(44 - 6 * u)
        dist = 5.4 - 0.5 * u
        tgt = np.array([0.0, 0.0, 0.62])
        eye = tgt + dist * np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
        return eye, tgt, 40
    if t < 8.2:
        u2 = (t - 4.0) / 4.2
        az = math.radians(-150 + 70 * u2)
        el = math.radians(40 + 6 * u2)
        dist = 4.6
        tgt = np.array([0.0, 0.55, 0.55])
        eye = tgt + dist * np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
        return eye, tgt, 42
    u = (t - 8.2) / (DUR - 8.2)
    az = math.radians(-62 + 40 * u)
    el = math.radians(50 - 6 * u)
    dist = 3.6
    tgt = np.array([0.0, 0.35, 0.80])
    eye = tgt + dist * np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
    return eye, tgt, 40

def marker_state(t):
    u = progress(t)
    pts, th = contour(u, u, 2)
    p = pts[0]
    d = np.array([-math.sin(th[0]), math.cos(th[0]), 0.0])
    return p, d, u

def main():
    args, output, nfr, frames = parse_args(35)
    find_font(400, True)
    ctx = create_gl_context()
    ctx.enable(moderngl.PROGRAM_POINT_SIZE)
    pp = ctx.program(vertex_shader=PVS, fragment_shader=PFS)
    lp = ctx.program(vertex_shader=LVS, fragment_shader=LFS)
    mp_ = ctx.program(vertex_shader=MVS, fragment_shader=MFS)
    ms = ctx.framebuffer(color_attachments=[ctx.renderbuffer((BW, BH), components=4, samples=4)],
                         depth_attachment=ctx.depth_renderbuffer((BW, BH), samples=4))
    rs = ctx.framebuffer(color_attachments=[ctx.renderbuffer((BW, BH), components=4)])
    surf = build_surface(); floor = build_floor(); grid = build_grid()
    craft = craft_mesh(); craft[:, :3] *= 1.05

    def pvao(arr):
        vbo = ctx.buffer(arr.tobytes())
        return ctx.vertex_array(pp, [(vbo, '3f 3f 1f 1f', 'in_pos', 'in_c', 'in_a', 'in_o')]), vbo
    surf_v = pvao(surf); floor_v = pvao(floor)
    gvbo = ctx.buffer(grid.tobytes())
    gvao = ctx.vertex_array(lp, [(gvbo, '3f 3f 1f', 'in_pos', 'in_c', 'in_a')])

    with Output(output, args.crf) as writer:
        for fi in frames:
            t = fi / FPS
            mpos, mdir, u = marker_state(t)
            eye, tgt, fov = camera_at(t, mpos, mdir)
            M = look_at(eye, tgt, fov, BW / BH)
            mvp = np.ascontiguousarray(M.T).astype('f4').tobytes()
            ms.use()
            ctx.clear(0.004, 0.012, 0.045, 1.0)
            ctx.enable(moderngl.BLEND)
            reveal = 1.0 if t > 2.6 else 0.55 + 0.45 * (t / 2.6)
            # grid lines
            ctx.disable(moderngl.DEPTH_TEST)
            ctx.blend_func = moderngl.SRC_ALPHA, moderngl.ONE
            lp['mvp'].write(mvp)
            gvao.render(moderngl.LINES)
            # points
            pp['mvp'].write(mvp); pp['reveal'].value = reveal
            pp['psize'].value = 0.06; pp['pscale'].value = 150.0; pp['soft'].value = 2.2
            floor_v[0].render(moderngl.POINTS)
            pp['psize'].value = 0.036
            surf_v[0].render(moderngl.POINTS)
            # pole markers: vertical glowing lines from floor to clipped top
            poles = []
            for (px, py) in ((0.0, 1.0), (0.0, -1.0)):
                n = 60
                for k in range(n):
                    zz = -0.55 + (HCAP * HS + 0.75 + 0.55) * k / (n - 1)
                    poles.append([px, py, zz, *hx('ff6a40'), 1.0, 0.0])
                    poles.append([px + 0.025, py, zz, *hx('ffb070'), 0.8, 0.0])
            pv, pb = pvao(np.array(poles, np.float32))
            pp['reveal'].value = 1.0
            pp['psize'].value = 0.07; pp['soft'].value = 2.0
            if reveal > 0.3:
                pv.render(moderngl.POINTS)
            pv.release(); pb.release()
            # orange trail
            if u > 0:
                pts, th = contour(0.0, u)
                trail = np.hstack([pts, np.tile(hx('ff7a1a'), (len(pts), 1)), np.ones((len(pts), 1)), np.zeros((len(pts), 1))]).astype(np.float32)
                pp['psize'].value = 0.46; pp['soft'].value = 3.2
                glow = trail.copy(); glow[:, 6] = 0.10
                gv, gb = pvao(glow); gv.render(moderngl.POINTS); gv.release(); gb.release()
                pp['psize'].value = 0.22; pp['soft'].value = 2.4
                mid = trail.copy(); mid[:, 6] = 0.55
                gv, gb = pvao(mid); gv.render(moderngl.POINTS); gv.release(); gb.release()
                pp['psize'].value = 0.11; pp['soft'].value = 1.6
                core = trail.copy(); core[:, 3:6] = hx('ffd08a')
                gv, gb = pvao(core); gv.render(moderngl.POINTS); gv.release(); gb.release()
                # craft with glow halo
            ctx.enable(moderngl.DEPTH_TEST)
            yaw = math.atan2(mdir[1], mdir[0])
            c, s_ = math.cos(yaw), math.sin(yaw)
            Rot = np.array([[c, -s_, 0], [s_, c, 0], [0, 0, 1]])
            cm = craft.copy()
            pos = cm[:, :3] @ Rot.T + mpos + np.array([0, 0, 0.10])
            nrm = cm[:, 3:6] @ Rot.T
            cm[:, :3] = pos; cm[:, 3:6] = nrm
            cb = ctx.buffer(cm.tobytes())
            cv = ctx.vertex_array(mp_, [(cb, '3f 3f 3f', 'in_pos', 'in_n', 'in_c')])
            # halo points around craft
            ctx.disable(moderngl.DEPTH_TEST)
            hp = np.array([[*(mpos + [0, 0, 0.10]), *hx('9ff6ff'), 0.55, 0.0]], np.float32)
            hv, hb = pvao(hp)
            pp['psize'].value = 1.3; pp['soft'].value = 3.0
            hv.render(moderngl.POINTS); hv.release(); hb.release()
            hp2 = np.array([[*(mpos + [0, 0, 0.10]), 1, 1, 1, 1.0, 0.0]], np.float32)
            hv, hb = pvao(hp2)
            pp['psize'].value = 0.28; pp['soft'].value = 2.0
            hv.render(moderngl.POINTS); hv.release(); hb.release()
            ctx.enable(moderngl.DEPTH_TEST)
            ctx.blend_func = moderngl.ONE, moderngl.ZERO
            mp_['mvp'].write(mvp); mp_['eye'].value = tuple(eye); mp_['glow'].value = 1.15
            cv.render(moderngl.TRIANGLES); cv.release(); cb.release()
            ctx.copy_framebuffer(rs, ms)
            band = Image.frombytes('RGB', (BW, BH), rs.read(components=3)).transpose(Image.FLIP_TOP_BOTTOM)
            img = compose(band, t, u, M, mpos, reveal)
            writer.write(img)

def project(M, p):
    v = M @ np.array([p[0], p[1], p[2], 1.0])
    if v[3] <= 0: return None
    x = (v[0] / v[3] * 0.5 + 0.5) * BW
    y = (0.5 - v[1] / v[3] * 0.5) * BH + BAND_TOP
    return x, y

def header_at(t):
    if t < 4.0: return "01   /   QUÉT ĐÁM MÂY ĐIỂM"
    if t < 8.2: return "02   /   ĐI THEO ĐƯỜNG CONG"
    return "03   /   SỐ VÒNG QUANH CỰC"

def compose(band, t, u, M, mpos, reveal_now=1.0):
    img = Image.new('RGB', (W, H), (0, 0, 0))
    d = ImageDraw.Draw(img)
    step = 57
    for x in range(0, W + 1, step):
        d.line([(x, 0), (x, BAND_TOP)], fill=(34, 34, 34), width=2)
        d.line([(x, BAND_BOT), (x, H)], fill=(34, 34, 34), width=2)
    for y in range(0, BAND_TOP + 1, step):
        d.line([(0, y), (W, y)], fill=(34, 34, 34), width=2)
    for y in range(BAND_BOT, H + 1, step):
        d.line([(0, y), (W, y)], fill=(34, 34, 34), width=2)
    img.paste(band, (0, BAND_TOP))
    d = ImageDraw.Draw(img)
    # header
    fh = font(700, 38)
    d.text((W / 2, BAND_TOP - 46), header_at(t), font=fh, fill=(110, 236, 246), anchor='mm')
    # vertical side label
    side = Image.new('RGBA', (520, 60), (0, 0, 0, 0))
    ImageDraw.Draw(side).text((0, 30), "GIẢI TÍCH PHỨC", font=font(600, 34), fill=(236, 64, 140), anchor='lm')
    side = side.rotate(90, expand=True)
    img.paste(side, (14, 560), side)
    # scene labels
    fl = font(600, 36)
    labs = [((1.0, 0.0, 0.02), "z = 1", (0, 44), (150, 255, 170)),
            ((-1.0, 0.0, 0.02), "z = −1", (0, 44), (150, 255, 170)),
            ((0.0, 1.0, HCAP * HS + 0.32), "cực z = i", (0, -30), (255, 140, 110)),
            ((0.0, -1.0, HCAP * HS + 0.32), "cực z = −i", (120, -30), (255, 140, 110))]
    for p, txt, (dx, dy), col in labs:
        if reveal_now < 1.0 and (p[0] + RX) / (2 * RX) > reveal_now: continue
        q = project(M, p)
        if q is None: continue
        x, y = q[0] + dx, q[1] + dy
        if not (BAND_TOP + 40 < y < BAND_BOT - 170): continue
        if not (70 < x < W - 70): continue
        d.text((x + 2, y + 2), txt, font=fl, fill=(0, 0, 0), anchor='mm')
        d.text((x, y), txt, font=fl, fill=col, anchor='mm')
    # bottom captions inside band
    fm = mono_font(46)
    yb = BAND_BOT - 150
    shade = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shade).rounded_rectangle([150, yb - 42, W - 150, yb + 92], radius=24, fill=(0, 4, 14, 170))
    img = Image.alpha_composite(img.convert('RGBA'), shade).convert('RGB')
    d = ImageDraw.Draw(img)
    d.text((W / 2 + 2, yb + 2), "f(z) = (z² − 1)/(z² + 1)", font=fm, fill=(0, 0, 0), anchor='mm')
    d.text((W / 2, yb), "f(z) = (z² − 1)/(z² + 1)", font=fm, fill=(120, 236, 246), anchor='mm')
    fc = font(500, 36)
    if t < 8.2:
        cap = "độ cao = |f(z)|,  cắt ngọn tại các cực"
    else:
        cap = "γ đi một vòng quanh cực z = i:   n(γ, i) = 1"
    d.text((W / 2 + 2, yb + 60), cap, font=fc, fill=(0, 0, 0), anchor='mm')
    d.text((W / 2, yb + 58), cap, font=fc, fill=(226, 232, 240), anchor='mm')
    return img

if __name__ == '__main__':
    main()
