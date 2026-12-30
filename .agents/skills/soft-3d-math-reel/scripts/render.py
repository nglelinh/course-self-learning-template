#!/usr/bin/env python3
"""Soft 3D math reel: pale panel, matte surfaces and a moving tracer.
Example scene: the complex logarithm shown as a spiral ramp.
Copy this script into a course's working directory and adapt the geometry and labels."""
import argparse, math, os, sys
import shutil, subprocess, tempfile, unicodedata
from functools import lru_cache
from pathlib import Path
import numpy as np
import moderngl
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
FPS = 30
DUR = 11.0


FONT_OVERRIDE = None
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
    override = FONT_OVERRIDE or os.environ.get("REEL_FONT")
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


def parse_args(default_crf):
    global FONT_OVERRIDE, GL_BACKEND
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-o", "--output", required=True, help="Output .mp4 (silent video) or .png (one still).")
    ap.add_argument("--time", type=float, default=None, help="Time in seconds for a PNG still (default: last frame).")
    ap.add_argument("--crf", type=int, default=default_crf, help=f"H.264 quality, 0-51 (default: {default_crf}).")
    ap.add_argument("--font", help="Override the sans-serif font file.")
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
    FONT_OVERRIDE, GL_BACKEND = args.font, args.gl_backend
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
BG = hx('ffffff'); STAGE = hx('f3f3ee')
BLUE = hx('6f97df')
POLE = hx('1b2233'); INK = hx('15171c'); GREY = hx('6b6b6b')
ORANGE = hx('d45613'); PATH = hx('1a1c22'); START = hx('3f6fd0')
GROUND = hx('f7f7f4'); RIM = hx('b9bcc4')

TAU = 2 * math.pi
R_IN, R_OUT = 0.42, 1.62
TURNS = 3.0
PITCH = 1.05
TH_MAX = TURNS * TAU
Z_TOP = TURNS * PITCH
ANT_R = 1.0
GAP = 0.62   # the ramp floats above the ground plane

def h_of(theta):
    return PITCH * theta / TAU

def norm(v):
    v = np.asarray(v, float); return v / np.linalg.norm(v)

class Mesh:
    def __init__(s):
        s.v = []; s.n = []; s.c = []; s.a = []
    def tri(s, p, q, r, col, alpha=1.0, n=None):
        if n is None:
            n = norm(np.cross(np.subtract(q, p), np.subtract(r, p)))
        for x in (p, q, r):
            s.v.append(x); s.n.append(n); s.c.append(col); s.a.append(alpha)
    def quad(s, a, b, c, d, col, alpha=1.0, n=None):
        s.tri(a, b, c, col, alpha, n); s.tri(a, c, d, col, alpha, n)
    def arrays(s):
        if not s.v:
            return np.zeros((0, 10), np.float32)
        return np.hstack([np.array(s.v), np.array(s.n), np.array(s.c), np.array(s.a)[:, None]]).astype(np.float32)

class ArrMesh(Mesh):
    def __init__(s, arr):
        super().__init__(); s.arr = arr
    def arrays(s):
        return s.arr

def helicoid_pt(r, th, lift=0.0):
    return np.array([r * math.cos(th), r * math.sin(th), h_of(th) + GAP + lift])

def build_helicoid(alpha=0.74):
    m = Mesh()
    nr, nt = 10, int(TURNS * 120)
    rs = np.linspace(R_IN, R_OUT, nr + 1)
    ts = np.linspace(0, TH_MAX, nt + 1)
    for i in range(nr):
        for j in range(nt):
            p = helicoid_pt(rs[i], ts[j]); q = helicoid_pt(rs[i+1], ts[j])
            r = helicoid_pt(rs[i+1], ts[j+1]); s_ = helicoid_pt(rs[i], ts[j+1])
            m.quad(p, q, r, s_, BLUE, alpha)
    return m

def build_spokes():
    m = Mesh()
    w = 0.012
    up = np.array([0, 0, 1.0])
    for k in range(int(TURNS * 12) + 1):
        th = k * TAU / 12
        if th > TH_MAX + 1e-9: break
        a = helicoid_pt(R_IN + 0.02, th, 0.006); b = helicoid_pt(R_OUT - 0.01, th, 0.006)
        d = np.array([-math.sin(th), math.cos(th), 0]) * w
        m.quad(a - d, b - d, b + d, a + d, hx('4a6fb8'), 0.7, n=up)
    for r in (R_OUT, R_IN):
        ts = np.linspace(0, TH_MAX, int(TURNS * 160) + 1)
        for j in range(len(ts) - 1):
            t0, t1 = ts[j], ts[j+1]
            a = helicoid_pt(r - 0.012, t0, 0.006); b = helicoid_pt(r + 0.012, t0, 0.006)
            c = helicoid_pt(r + 0.012, t1, 0.006); d = helicoid_pt(r - 0.012, t1, 0.006)
            m.quad(a, b, c, d, hx('5b80c6'), 0.5, n=up)
    # radial cut edges at start and end of the ramp
    for th in (0.0, TH_MAX):
        a = helicoid_pt(R_IN, th, 0.006); b = helicoid_pt(R_OUT, th, 0.006)
        d = np.array([-math.sin(th), math.cos(th), 0]) * 0.014
        m.quad(a - d, b - d, b + d, a + d, hx('4f74bd'), 0.6, n=up)
    return m

def cylinder(p0, p1, rad, col, alpha=1.0, n=24, caps=True):
    m = Mesh()
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    ax = norm(p1 - p0)
    tmp = np.array([1.0, 0, 0]) if abs(ax[0]) < 0.9 else np.array([0, 1.0, 0])
    u = norm(np.cross(ax, tmp)); v = np.cross(ax, u)
    ring0, ring1, ns = [], [], []
    for k in range(n + 1):
        a = TAU * k / n
        nn = math.cos(a) * u + math.sin(a) * v
        ns.append(nn); ring0.append(p0 + rad * nn); ring1.append(p1 + rad * nn)
    for k in range(n):
        for (x, nn) in ((ring0[k], ns[k]), (ring1[k], ns[k]), (ring1[k+1], ns[k+1])):
            m.v.append(x); m.n.append(nn); m.c.append(col); m.a.append(alpha)
        for (x, nn) in ((ring0[k], ns[k]), (ring1[k+1], ns[k+1]), (ring0[k+1], ns[k+1])):
            m.v.append(x); m.n.append(nn); m.c.append(col); m.a.append(alpha)
    if caps:
        for k in range(n):
            m.tri(p1, ring1[k], ring1[k+1], col, alpha, n=ax)
            m.tri(p0, ring0[k+1], ring0[k], col, alpha, n=-ax)
    return m

def sphere(c, rad, col, alpha=1.0, scale=(1, 1, 1), rot=0.0, nu=20, nv=12):
    m = Mesh()
    c = np.asarray(c, float)
    cr, sr = math.cos(rot), math.sin(rot)
    def P(i, j):
        th = math.pi * i / nv; ph = TAU * j / nu
        x = rad * scale[0] * math.sin(th) * math.cos(ph)
        y = rad * scale[1] * math.sin(th) * math.sin(ph)
        z = rad * scale[2] * math.cos(th)
        p = c + np.array([x * cr - y * sr, x * sr + y * cr, z])
        n = norm([math.sin(th) * math.cos(ph) / scale[0], math.sin(th) * math.sin(ph) / scale[1], math.cos(th) / max(scale[2], 1e-3)])
        return p, norm([n[0] * cr - n[1] * sr, n[0] * sr + n[1] * cr, n[2]])
    for i in range(nv):
        for j in range(nu):
            pts = [P(i, j), P(i+1, j), P(i+1, j+1), P(i, j+1)]
            for idx in ((0, 1, 2), (0, 2, 3)):
                for t in idx:
                    p, n = pts[t]; m.v.append(p); m.n.append(n); m.c.append(col); m.a.append(alpha)
    return m

def disk(center, rad, z, col, alpha=1.0, n=128):
    m = Mesh(); c = np.asarray(center, float)
    for k in range(n):
        a0 = TAU * k / n; a1 = TAU * (k + 1) / n
        m.tri([c[0], c[1], z], [c[0] + rad * math.cos(a0), c[1] + rad * math.sin(a0), z],
              [c[0] + rad * math.cos(a1), c[1] + rad * math.sin(a1), z], col, alpha, n=np.array([0, 0, 1.0]))
    return m

def ring(center, rad, z, width, col, alpha=1.0, n=160, a_from=0.0, a_to=TAU):
    m = Mesh(); c = np.asarray(center, float)
    ts = np.linspace(a_from, a_to, n + 1)
    for k in range(n):
        t0, t1 = ts[k], ts[k+1]
        pts = []
        for rr, t in ((rad - width/2, t0), (rad + width/2, t0), (rad + width/2, t1), (rad - width/2, t1)):
            pts.append([c[0] + rr * math.cos(t), c[1] + rr * math.sin(t), z])
        m.quad(*pts, col, alpha, n=np.array([0, 0, 1.0]))
    return m

def tube(points, rad, col, alpha=1.0, n=10):
    m = Mesh()
    P = [np.asarray(p, float) for p in points]
    rings = []
    for i, p in enumerate(P):
        if i == 0: t = P[1] - P[0]
        elif i == len(P) - 1: t = P[-1] - P[-2]
        else: t = P[i+1] - P[i-1]
        t = norm(t)
        tmp = np.array([0, 0, 1.0]) if abs(t[2]) < 0.9 else np.array([1.0, 0, 0])
        u = norm(np.cross(t, tmp)); v = np.cross(t, u)
        rings.append([(p + rad * (math.cos(TAU*k/n) * u + math.sin(TAU*k/n) * v),
                       math.cos(TAU*k/n) * u + math.sin(TAU*k/n) * v) for k in range(n + 1)])
    for i in range(len(P) - 1):
        for k in range(n):
            for (x, nn) in (rings[i][k], rings[i+1][k], rings[i+1][k+1]):
                m.v.append(x); m.n.append(nn); m.c.append(col); m.a.append(alpha)
            for (x, nn) in (rings[i][k], rings[i+1][k+1], rings[i][k+1]):
                m.v.append(x); m.n.append(nn); m.c.append(col); m.a.append(alpha)
    return m

def merge(meshes):
    arrs = [m.arrays() for m in meshes if len(m.arrays())]
    return np.vstack(arrs) if arrs else np.zeros((0, 10), np.float32)

def ant(pos, heading, col, size=1.0):
    pos = np.asarray(pos, float)
    f = np.array([math.cos(heading), math.sin(heading), 0.0]); s = np.array([-math.sin(heading), math.cos(heading), 0.0])
    up = np.array([0, 0, 1.0])
    L = 0.15 * size
    parts = []
    body_z = pos + up * L * 0.6
    parts.append(sphere(body_z - f * L * 1.25, L * 0.62, col, scale=(1.35, 1.0, 0.9), rot=heading))
    parts.append(sphere(body_z, L * 0.42, col, scale=(1.1, 1.0, 0.95), rot=heading))
    parts.append(sphere(body_z + f * L * 0.95, L * 0.40, col, scale=(1.0, 1.0, 0.95), rot=heading))
    for off in (-0.45, 0.05, 0.5):
        for side in (-1, 1):
            base = body_z + f * L * off
            knee = base + s * side * L * 0.75 + f * L * (off * 0.6) + up * L * 0.25
            foot = base + s * side * L * 1.25 + f * L * (off * 1.1) - up * L * 0.6
            parts.append(cylinder(base, knee, L * 0.085, col, n=6, caps=False))
            parts.append(cylinder(knee, foot, L * 0.075, col, n=6, caps=False))
    for side in (-1, 1):
        a0 = body_z + f * L * 1.2
        a1 = a0 + f * L * 0.7 + s * side * L * 0.55 + up * L * 0.45
        parts.append(cylinder(a0, a1, L * 0.045, col, n=5, caps=False))
    return parts

class Camera:
    def __init__(s, azim, elev, dist, target, fov_deg, W, H):
        s.eye = np.array(target) + dist * np.array([math.cos(elev) * math.cos(azim), math.cos(elev) * math.sin(azim), math.sin(elev)])
        f = norm(np.array(target) - s.eye)
        r = norm(np.cross(f, [0, 0, 1.0])); u = np.cross(r, f)
        V = np.eye(4); V[0, :3] = r; V[1, :3] = u; V[2, :3] = -f
        V[:3, 3] = -V[:3, :3] @ s.eye
        a = W / H; t = 1 / math.tan(math.radians(fov_deg) / 2); zn, zf = 0.1, 100
        P = np.zeros((4, 4)); P[0, 0] = t / a; P[1, 1] = t; P[2, 2] = (zf + zn) / (zn - zf); P[2, 3] = 2 * zf * zn / (zn - zf); P[3, 2] = -1
        s.V = V; s.M = P @ V; s.W = W; s.Hh = H
    def project(s, p):
        q = s.M @ np.array([*p, 1.0]); q = q[:3] / q[3]
        return np.array([(q[0] + 1) / 2 * s.W, (1 - q[1]) / 2 * s.Hh])

VS = """
#version 330
uniform mat4 mvp; uniform mat4 view;
in vec3 in_pos; in vec3 in_n; in vec3 in_c; in float in_a;
out vec3 v_n; out vec3 v_c; out float v_a;
void main(){ gl_Position = mvp*vec4(in_pos,1.0); v_n=in_n; v_c=in_c; v_a=in_a; }
"""
FS = """
#version 330
uniform vec3 light; uniform float mode; uniform float shadow_alpha;
in vec3 v_n; in vec3 v_c; in float v_a;
out vec4 frag;
void main(){
  if (mode > 0.5) { frag = vec4(0.45,0.48,0.55, shadow_alpha); return; }
  vec3 n = normalize(v_n);
  float d = abs(dot(n, normalize(light)));
  float hemi = 0.5 + 0.5*n.z;
  float shade = 0.72 + 0.20*d + 0.08*hemi;
  frag = vec4(v_c * shade, v_a);
}
"""

class Renderer:
    def __init__(s, w, h):
        s.ctx = create_gl_context()
        s.prog = s.ctx.program(vertex_shader=VS, fragment_shader=FS)
        s.msaa = s.ctx.framebuffer(color_attachments=[s.ctx.renderbuffer((w, h), components=4, samples=4)],
                                   depth_attachment=s.ctx.depth_renderbuffer((w, h), samples=4))
        s.res = s.ctx.framebuffer(color_attachments=[s.ctx.renderbuffer((w, h), components=4)])
        s.sh_ms = s.ctx.framebuffer(color_attachments=[s.ctx.renderbuffer((w, h), components=4, samples=4)],
                                    depth_attachment=s.ctx.depth_renderbuffer((w, h), samples=4))
        s.sh_res = s.ctx.framebuffer(color_attachments=[s.ctx.renderbuffer((w, h), components=4)])
        s.w, s.h = w, h
    def draw(s, cam, opaque, transp, shadow=None, shadow_alpha=0.32, bg=(1, 1, 1)):
        ctx = s.ctx; s.msaa.use(); ctx.clear(*bg, 1.0)
        ctx.enable(moderngl.DEPTH_TEST)
        s.prog['mvp'].write(np.ascontiguousarray(cam.M.T).astype('f4').tobytes())
        s.prog['light'].value = tuple(norm([-0.4, -0.7, 1.0]))
        def put(arr, mode=0.0):
            if len(arr) == 0: return
            vbo = ctx.buffer(arr.tobytes())
            vao = ctx.vertex_array(s.prog, [(vbo, '3f 3f 3f 1f', 'in_pos', 'in_n', 'in_c', 'in_a')])
            s.prog['mode'].value = mode
            vao.render(moderngl.TRIANGLES); vao.release(); vbo.release()
        ctx.disable(moderngl.BLEND)
        s.prog['shadow_alpha'].value = shadow_alpha
        put(opaque)
        ctx.enable(moderngl.BLEND); ctx.blend_func = moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA
        ctx.depth_mask = False
        put(transp)
        ctx.depth_mask = True
        img = s._read(s.msaa, s.res)
        if shadow is None:
            return img
        s.sh_ms.use(); ctx.clear(0, 0, 0, 0)
        ctx.disable(moderngl.BLEND); ctx.disable(moderngl.DEPTH_TEST)
        put(shadow, 1.0)
        ctx.copy_framebuffer(s.sh_res, s.sh_ms)
        shm = np.asarray(Image.frombytes('RGBA', (s.w, s.h), s.sh_res.read(components=4)).transpose(Image.FLIP_TOP_BOTTOM))[:, :, 3] / 255.0
        base = np.asarray(img).astype(float)
        on_ground = (np.abs(base - 255).sum(2) > 3)[:, :, None]   # never tint the white backdrop
        a = (shm * shadow_alpha)[:, :, None] * on_ground
        col = np.array([112, 120, 138], float)
        out = base * (1 - a) + col * a
        return Image.fromarray(out.astype(np.uint8))

    def _read(s, src, dst):
        s.ctx.copy_framebuffer(dst, src)
        data = dst.read(components=3)
        return Image.frombytes('RGB', (s.w, s.h), data).transpose(Image.FLIP_TOP_BOTTOM)

def theta_at(t):
    if t < 0.4: return 0.0
    if t > 8.6: return 3 * TAU
    u = (t - 0.4) / 8.2
    return 3 * TAU * (u * u * (3 - 2 * u) * 0.35 + u * 0.65)

def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)

def subtitle_at(t):
    if t < 2.6: return "Con kiến đi vòng quanh điểm 0."
    if t < 5.6: return "Phía trên nó, logarit leo lên một dốc xoắn."
    if t < 8.8: return "Sau một vòng, con kiến về chỗ cũ nhưng logarit cao hơn 2π."
    return "Vì thế số 1 có vô số logarit: 0, 2πi, 4πi, …"

DIST = 16.2
TZ = 1.80

def main():
    args, output, nfr, frames = parse_args(20)
    R = Renderer(W, H)
    cam = Camera(azim=math.radians(-90 + 6), elev=math.radians(26), dist=DIST, target=(0, 0, TZ), fov_deg=28, W=W, H=H)
    static_op = [disk((0, 0), 1.80, 0.0, GROUND), ring((0, 0), 1.80, 0.002, 0.025, RIM),
                 ring((0, 0), ANT_R, 0.003, 0.035, PATH),
                 cylinder((0, 0, 0.0), (0, 0, Z_TOP + GAP + 0.02), 0.035, POLE, n=32),
                 sphere((ANT_R, 0, 0.012), 0.045, START)]
    static_opaque = merge(static_op)
    static_transp = merge([build_helicoid(), build_spokes()])
    L = norm([-0.4, -0.7, 1.0])
    sh = Mesh(); nr, nt = 4, int(TURNS * 60)
    rs = np.linspace(R_IN, R_OUT, nr + 1); ts = np.linspace(0, TH_MAX, nt + 1)
    def proj(p):
        k = p[2] / L[2]; return np.array([p[0] - k * L[0], p[1] - k * L[1], 0.004])
    for i in range(nr):
        for j in range(nt):
            sh.quad(proj(helicoid_pt(rs[i], ts[j])), proj(helicoid_pt(rs[i+1], ts[j])),
                    proj(helicoid_pt(rs[i+1], ts[j+1])), proj(helicoid_pt(rs[i], ts[j+1])), (0, 0, 0), 1.0)
    shadow = sh.arrays()
    with Output(output, args.crf) as writer:
        for fi in frames:
            t = fi / FPS
            th = theta_at(t)
            dyn = []
            if th > 0.01:
                tt = np.linspace(0, th, max(3, int(th / 0.04)))
                dyn.append(tube([(ANT_R * math.cos(a), ANT_R * math.sin(a), 0.012) for a in tt], 0.022, PATH, n=8))
                dyn.append(tube([(ANT_R * math.cos(a), ANT_R * math.sin(a), h_of(a) + GAP + 0.02) for a in tt], 0.026, ORANGE, n=8))
            gpos = np.array([ANT_R * math.cos(th), ANT_R * math.sin(th), 0.0])
            lpos = np.array([ANT_R * math.cos(th), ANT_R * math.sin(th), h_of(th) + GAP])
            dyn.append(cylinder(gpos + [0, 0, 0.01], lpos, 0.009, ORANGE, n=8, caps=False))
            heading = th + math.pi / 2
            dyn += ant(gpos, heading, INK, 1.0)
            dyn += ant(lpos, heading, ORANGE, 1.0)
            lab_alpha = ease((t - 8.8) / 0.8)
            if lab_alpha > 0:
                for k in range(4):
                    dyn.append(sphere((ANT_R, 0, h_of(k * TAU) + GAP + 0.02), 0.06, ORANGE))
            img = R.draw(cam, merge([ArrMesh(static_opaque)] + dyn), static_transp, shadow)
            img = compose(img, cam, t, th, lab_alpha)
            writer.write(img)

def compose(scene, cam, t, th, lab_alpha):
    canvas = Image.new('RGB', (W, H), (255, 255, 255))
    panel = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(panel).rounded_rectangle([40, 236, 1040, 1122], radius=26, fill=(243, 243, 238, 255))
    canvas = Image.alpha_composite(canvas.convert('RGBA'), panel).convert('RGB')
    # paste scene where it differs from white
    sc = np.asarray(scene).astype(int); cv = np.asarray(canvas).astype(int)
    mask = (np.abs(sc - 255).sum(2) > 6)
    yy, xx = np.mgrid[0:H, 0:W]
    inside = (xx >= 40) & (xx <= 1040) & (yy >= 236) & (yy <= 1122)
    mask &= inside
    out = cv.copy(); out[mask] = sc[mask]
    img = Image.fromarray(out.astype(np.uint8))
    d = ImageDraw.Draw(img)
    ft = font(900, 66); fs = font(400, 40)
    title = "Logarit phức"
    d.text((W/2, 76), title, font=ft, fill=(10, 10, 10), anchor='mm')
    d.text((W/2, 172), subtitle_at(t), font=fs, fill=(28, 30, 25), anchor='mm')
    # labels in scene
    fl = font(600, 40); fn = font(700, 84); fsm = font(500, 34)
    p0 = cam.project((0.0, -0.25, -0.02))
    d.text((p0[0] - 34, p0[1] + 10), "0", font=fl, fill=(15, 15, 15), anchor='mm')
    p1 = cam.project((ANT_R + 0.12, -0.12, 0.0))
    d.text((p1[0] + 16, p1[1] + 22), "1", font=fl, fill=(63, 111, 208), anchor='mm')
    if lab_alpha > 0:
        for k, txt in ((0, "0"), (1, "2πi"), (2, "4πi"), (3, "6πi")):
            q = cam.project((R_OUT, 0, h_of(k * TAU) + GAP))
            x0 = q[0] + 26
            col = tuple(int(255 + (c*255 - 255) * lab_alpha) for c in ORANGE)
            for xx in np.arange(x0, x0 + 70, 16):
                d.line([(xx, q[1]), (xx + 8, q[1])], fill=col, width=3)
            d.text((x0 + 84, q[1]), txt, font=fl, fill=col, anchor='lm')
    # bottom readouts
    turns = th / TAU
    height = h_of(th) / PITCH * TAU  # in units where one floor = 2*pi
    left_lab = "số vòng quanh 0"; right_lab = "độ cao trên dốc"
    right_val = f"{height:.2f}".replace('.', ',')
    if lab_alpha > 0.5:
        right_lab = "log 1 ="; right_val = "0, 2πi, 4πi, …"
    d.text((W*0.29, 1162), left_lab, font=fsm, fill=(90, 90, 90), anchor='mm')
    d.text((W*0.71, 1162), right_lab, font=fsm, fill=(90, 90, 90), anchor='mm')
    d.text((W*0.29, 1242), f"{turns:.2f}".replace('.', ','), font=fn, fill=(10, 10, 10), anchor='mm')
    d.text((W*0.71, 1242), right_val, font=fn if lab_alpha <= 0.5 else font(700, 64), fill=tuple(int(c*255) for c in ORANGE), anchor='mm')
    return img

if __name__ == '__main__':
    main()
