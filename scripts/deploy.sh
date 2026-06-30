#!/usr/bin/env sh
#
# deploy.sh — menjalankan aplikasi Flask sebagai background process.
# Mirip pola "deliver.sh" pada lab React App: aplikasi dijalankan secara
# asynchronous (diakhiri tanda '&') agar tidak menahan eksekusi pipeline,
# lalu PID-nya disimpan ke .pidfile untuk dimatikan oleh kill.sh.

echo 'Menjalankan aplikasi Flask (kalkulator web) di background pada port 5000...'
set -x
python sources/app.py &
sleep 3
echo $! > .pidfile
set +x

echo 'Aplikasi sedang berjalan.'
echo 'Kunjungi http://localhost:5000 untuk mencoba kalkulator web.'
echo '(Inilah alasan parameter "-p 5000:5000" diberikan pada stage Deploy.)'
