#!/usr/bin/env sh
#
# kill.sh — menghentikan proses aplikasi Flask menggunakan PID yang
# tersimpan di .pidfile (ditulis oleh deploy.sh). Dipanggil setelah
# jeda 1 menit sehingga aplikasi otomatis berakhir dan pipeline sukses.

echo 'Menghentikan aplikasi Flask menggunakan PID pada .pidfile...'
set -x
kill "$(cat .pidfile)"
