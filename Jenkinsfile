/*
 * Jenkinsfile — submission-cicd-pipeline-robiulawal (Proyek Akhir / CD Pipeline)
 * ----------------------------------------------------------------------------
 * SCRIPTED PIPELINE (memenuhi Saran 3 — bukan declarative).
 * Aplikasi: Python + Flask (memenuhi Saran 5; app dimodifikasi jadi web app).
 *
 * Stage pipeline:
 *   Build  -> Test  -> Manual Approval  -> Deploy
 *
 * Pemetaan kriteria Proyek Akhir:
 *   - Kriteria 2: stage 'Deploy' (nama harus persis "Deploy").
 *   - Kriteria 3: setelah deploy, aplikasi berjalan 1 menit (sleep 60) lalu
 *                 otomatis berakhir sehingga eksekusi pipeline sukses.
 *   - Kriteria 4: stage 'Manual Approval' sebelum Deploy dengan opsi
 *                 "Lanjutkan ke tahap Deploy?" (Proceed/Abort).
 *
 * Agent dijalankan di dalam Docker container (lewat docker:dind / DOCKER_HOST),
 * sama seperti setup pada lab React App.
 */
node {

    stage('Checkout') {
        // WAJIB di scripted pipeline: berbeda dengan declarative, scripted pipeline
        // TIDAK melakukan checkout otomatis. Tanpa baris ini, workspace kosong.
        checkout scm
    }

    stage('Build') {
        docker.image('python:3.12-slim').inside('-u root') {
            echo 'Memasang dependency & meng-compile source Python (cek syntax error)...'
            sh 'pip install --no-cache-dir -r requirements.txt'
            sh 'python -m py_compile sources/add2vals.py sources/calc.py sources/operations.py sources/app.py'
            // Simpan hasil compile agar bisa dipakai stage berikutnya.
            stash name: 'compiled-results', includes: 'sources/*.py*'
        }
    }

    stage('Test') {
        // -u root agar 'pip install' punya izin tulis ke site-packages container.
        docker.image('python:3.12-slim').inside('-u root') {
            echo 'Menjalankan unit test dengan pytest...'
            sh 'pip install --no-cache-dir -r requirements.txt'
            try {
                sh 'python -m pytest --junit-xml test-reports/results.xml sources/test_calc.py sources/test_operations.py'
            } finally {
                // junit step menampilkan hasil test di UI Jenkins/Blue Ocean.
                junit 'test-reports/results.xml'
            }
        }
    }

    /*
     * Kriteria 4 — Manual Approval (continuous delivery).
     * 'input' menampilkan opsi Proceed (lanjut ke Deploy) atau Abort (hentikan).
     * Diletakkan SEBELUM stage Deploy.
     */
    stage('Manual Approval') {
        input message: 'Lanjutkan ke tahap Deploy?', ok: 'Proceed'
    }

    /*
     * Kriteria 2 & 3 — Deploy.
     * Aplikasi Flask dijalankan di background (port 5000), dibiarkan berjalan
     * selama 1 menit (sleep 60) agar bisa diakses/dicoba, lalu dihentikan
     * otomatis sehingga eksekusi pipeline berakhir sukses.
     */
    stage('Deploy') {
        docker.image('python:3.12-slim').inside('-u root -p 5000:5000') {
            sh 'pip install --no-cache-dir -r requirements.txt'
            sh 'sh scripts/deploy.sh'   // start Flask di background (tulis .pidfile)
            sh 'sleep 60'               // jeda 1 menit (aplikasi tetap berjalan)
            sh 'sh scripts/kill.sh'     // aplikasi otomatis berakhir
        }
    }
}
