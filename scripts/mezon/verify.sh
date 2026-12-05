#!/bin/bash
# usage: verify.sh <project> <lesson_path>
P="$1"; L="$2"; B="https://$P.pages.dev"
curl -s -o /dev/null -w "/ -> %{http_code}\n" "$B/"
curl -s -o /dev/null -w "lesson -> %{http_code} %{redirect_url}\n" -H "Accept: text/html" "$B$L"
loc=$(curl -s -o /dev/null -w "%{redirect_url}" "$B/auth/login?return=/")
python3 -c "import sys,urllib.parse as u;p=u.urlparse(sys.argv[1]);q=u.parse_qs(p.query);print('auth ->',p.netloc+p.path,q.get('redirect_uri'))" "$loc"
m=$(curl -s -o /dev/null -w "%{redirect_url}" "$loc")
case "$m" in *account.mezon.ai*) echo "mezon: redirect_uri ACCEPTED";; *redirect_uri*) echo "mezon: redirect_uri NOT REGISTERED";; *) echo "mezon: other -> ${m:0:120}";; esac
