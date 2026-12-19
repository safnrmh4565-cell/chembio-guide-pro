"""Selected practice questions from the supplied question bank; editorial keys."""
from data import BANK_SOAL
# Option indices are zero-based. Keys are proposed editorial answers, not official lecturer keys.
KEYS = {
'BS-01': (1, 'Trigliserida bersifat dominan nonpolar; interaksi dengan pelarut nonpolar lebih menguntungkan daripada air.'),
'BS-02': (0, 'Tiga gugus hidroksil gliserol dapat berikatan hidrogen dengan air.'),
'BS-09': (0, 'Sesuai angka khusus dalam soal: 5 × 0,1115 × 50 / 50 = 0,5575. Untuk perhitungan standar KOH, gunakan 56,1 g/mol, bukan angka soal ini.'),
'BS-10': (0, 'Kondisi gelap membantu mengurangi oksidasi iodida akibat cahaya; iodin yang dilepas kemudian dititrasi.'),
'BS-11': (0, 'Amilosa dominan berikatan α-1,4; amilopektin juga memiliki titik cabang α-1,6. Proporsi bergantung sumber pati.'),
'BS-12': (1, 'Pencucian basa membantu menghilangkan protein pengotor; tahap penetralan mengembalikan pH.'),
'BS-13': (1, 'Kompleks amilosa–butanol membantu pemisahan fraksi berdasarkan kelarutan.'),
'BS-15': (0, 'Selisih massa b−a mewakili residu dalam metode diktat; dibagi bobot sampel lalu dikali 100%.'),
'BS-18': (1, 'Di sekitar pI, muatan bersih kasein rendah sehingga kelarutan berkurang dan pengendapan terjadi.'),
'BS-19': (1, 'Biuret mendeteksi ikatan peptida; ninhidrin bereaksi dengan gugus amino bebas. Warna dapat berbeda menurut jenis asam amino.'),
'BS-21': (2, 'Modul Biuret menggunakan pembacaan 550 nm dan BSA sebagai standar; ikuti kondisi metode setempat.'),
'BS-22': (3, 'Faktor konversi susu yang disebut pada materi adalah 6,38; faktor bergantung jenis bahan.'),
'BS-23': (1, 'pI alanin = (2,34 + 9,69)/2 = 6,015.'),
'BS-24': (0, 'Dua pKa yang mengapit spesies bermuatan nol adalah 2,09 dan 3,86; reratanya 2,975.'),
'BS-27': (1, 'SDS mendenaturasi protein dan memberi rasio muatan terhadap massa yang relatif seragam.'),
'BS-28': (0, 'Holoenzim merupakan kompleks aktif apoenzim dan kofaktor yang diperlukan.'),
'BS-29': (1, 'Laktase menghidrolisis ikatan β-1,4 pada laktosa menjadi glukosa dan galaktosa.'),
'BS-32': (0, 'Perubahan kondisi dapat mengganggu interaksi yang menjaga konformasi dan fungsi situs aktif.'),
'BS-33': (0, 'Model Michaelis–Menten: v = Vmax[S]/(Km+[S]).'),
'BS-34': (0, 'Reseptor peptida umumnya berada di membran; steroid umumnya bekerja melalui reseptor intraseluler. Tidak semua hormon peptida memakai cAMP.'),
'BS-37': (0, 'Pilihan ini mengikuti kondisi KCKT yang dilaporkan pada modul. Kondisi instrumen dapat berbeda pada metode lain.'),
'BS-38': (0, 'ELISA memakai pengenalan spesifik antibodi dan sinyal enzimatik. Panjang gelombang mengikuti kit yang dipakai.'),
'BS-39': (0, 'Vitamin A, D, E, K larut lemak, sedangkan kelompok B dan C larut air.'),
'BS-43': (0, 'Asam askorbat mereduksi DCPIP; kelebihan dye pada titik akhir menimbulkan warna merah jambu sesuai metode.'),
}
QUESTIONS = [dict(q, answer=KEYS[q['id']][0], explanation=KEYS[q['id']][1]) for q in BANK_SOAL if q['id'] in KEYS]

def grade(questions, answers):
    return sum(answers.get(q['id']) == q['answer'] for q in questions), len(questions)
