#!/usr/bin/env bash
# Ejecutar en Linux con Docker Compose 2.24.4+, OpenSSL y curl.
set -euo pipefail
material="$(mktemp -d)"
export ASC_PKI="$material/proxy"
mkdir "$ASC_PKI"
export ASC_INGESTA="$(openssl rand -hex 24)"
export ASC_OPERADOR="$(openssl rand -hex 24)"
ensayo="asc01-ensayo-$$"
compose=(docker compose -p "$ensayo" -f compose.yaml -f compose.piloto.yaml)
limpiar() {
    "${compose[@]}" down -v || true
    rm -rf -- "$material"
}
trap limpiar EXIT
openssl req -x509 -newkey rsa:2048 -nodes -days 1 -subj /CN=ASC-Prueba -keyout "$material/ca.key" -out "$material/ca.crt" 2>/dev/null
for nombre in servidor cliente; do
    openssl req -new -newkey rsa:2048 -nodes -subj "/CN=$nombre" -keyout "$material/$nombre.key" -out "$material/$nombre.csr" 2>/dev/null
    if [[ "$nombre" == servidor ]]; then
        printf 'subjectAltName=DNS:localhost\nextendedKeyUsage=serverAuth\n' > "$material/$nombre.ext"
    else
        printf 'extendedKeyUsage=clientAuth\n' > "$material/$nombre.ext"
    fi
    openssl x509 -req -days 1 -in "$material/$nombre.csr" -CA "$material/ca.crt" -CAkey "$material/ca.key" -CAcreateserial -extfile "$material/$nombre.ext" -out "$material/$nombre.crt" 2>/dev/null
done
cp "$material"/{ca.crt,servidor.crt,servidor.key} "$ASC_PKI/"
"${compose[@]}" up --build -d --wait
url=https://localhost:8443/salud
curl -fsS --retry 8 --retry-connrefused --cacert "$material/ca.crt" --cert "$material/cliente.crt" --key "$material/cliente.key" "$url" | python -c "import json,sys; assert json.load(sys.stdin)['activo']=='ASC-01'"
if curl -fsS --cacert "$material/ca.crt" "$url" >/dev/null 2>&1; then
    echo "Se aceptó una consulta sin certificado" >&2
    exit 1
fi
echo "Piloto verificado: lectura autenticada y rechazo sin certificado."
