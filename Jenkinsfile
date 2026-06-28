/*
 * Jenkinsfile — submission-cicd-pipeline-robiulawal
 * --------------------------------------------------
 * SCRIPTED PIPELINE (memenuhi Saran 3 — bukan declarative).
 * Aplikasi: Python (memenuhi Saran 5).
 * Stage wajib pada submission: Build dan Test.
 *
 * Agent dijalankan di dalam Docker container (lewat docker:dind / DOCKER_HOST),
 * sama seperti setup pada lab React App.
 */
node {

    stage('Checkout') {
        // WAJIB di scripted pipeline: berbeda dengan declarative, scripted pipeline
        // TIDAK melakukan checkout otomatis. Tanpa baris ini, workspace kosong
        // sehingga folder sources/ tidak ditemukan saat Build.
        checkout scm
    }

    stage('Build') {
        docker.image('python:3.12-alpine').inside {
            echo 'Meng-compile source Python untuk memastikan tidak ada syntax error...'
            sh 'python -m py_compile sources/add2vals.py sources/calc.py'
            // Simpan hasil compile agar bisa dipakai stage berikutnya.
            stash name: 'compiled-results', includes: 'sources/*.py*'
        }
    }

    stage('Test') {
        // -u root agar 'pip install' punya izin tulis ke site-packages container.
        docker.image('python:3.12-alpine').inside('-u root') {
            echo 'Menjalankan unit test dengan pytest...'
            sh 'pip install --no-cache-dir pytest'
            try {
                sh 'python -m pytest --junit-xml test-reports/results.xml sources/test_calc.py'
            } finally {
                // junit step menampilkan hasil test di UI Jenkins/Blue Ocean.
                junit 'test-reports/results.xml'
            }
        }
    }

    /*
     * Stage 'Deliver' di bawah ini OPSIONAL (tidak diwajibkan submission).
     * Aktifkan jika ingin menghasilkan artifact binary dengan PyInstaller.
     *
     * stage('Deliver') {
     *     def IMAGE = 'cdrx/pyinstaller-linux:python3'
     *     dir("${env.BUILD_ID}") {
     *         unstash name: 'compiled-results'
     *         sh "docker run --rm -v \$(pwd)/sources:/src ${IMAGE} 'pyinstaller -F add2vals.py'"
     *         archiveArtifacts "sources/dist/add2vals"
     *     }
     * }
     */
}
