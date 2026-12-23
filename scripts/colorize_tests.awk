# Colorea la salida de los tests de Odoo: verde = pasó, rojo = falló.
# Muestra solo líneas relevantes; el log completo queda en /tmp/odoo_test.log (ver Makefile).
BEGIN {
    G = "\033[1;32m"; R = "\033[1;31m"; Y = "\033[1;33m"; B = "\033[1m"; N = "\033[0m"
    pass = 0; fail = 0; pending = ""
}
function flush(   s) {
    if (pending != "") {
        printf "%s  ✔ PASS%s  %s\n", G, N, pending
        pass++; pending = ""
    }
}
/Starting [A-Za-z0-9_]+\.test_[A-Za-z0-9_]+/ {
    flush()
    match($0, /Starting [A-Za-z0-9_.]+/)
    pending = substr($0, RSTART + 9, RLENGTH - 9)
    next
}
/(FAIL|ERROR): [A-Za-z0-9_]+\.test_[A-Za-z0-9_]+/ {
    match($0, /(FAIL|ERROR): [A-Za-z0-9_]+\.test_[A-Za-z0-9_]+/)
    name = substr($0, RSTART, RLENGTH); sub(/^(FAIL|ERROR): /, "", name)
    if (pending == name) pending = ""
    printf "%s  ✘ FAIL%s  %s\n", R, N, name
    fail++; infail = 1; next
}
infail && /^(Traceback|  File|[A-Za-z]*(Error|Exception)|    )/ { print R "    " $0 N; next }
/odoo.tests.result:/ {
    flush()
    printf "\n%s%s%s\n", ($0 ~ /[^0-9]0 failed, 0 error/ ? G : R), $0, N
    next
}
END {
    flush()
    printf "%sResumen:%s %s%d pasaron%s, %s%d fallaron%s\n", B, N, G, pass, N, (fail ? R : G), fail, N
    exit (fail ? 1 : 0)
}
