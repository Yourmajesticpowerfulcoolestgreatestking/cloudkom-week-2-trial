import os
import json
import re
import glob

# Categorization mapping for all 100 thought experiments
CATEGORY_MAP = {
    # Etika & Moralitas
    4: "Etika & Moralitas", 5: "Etika & Moralitas", 7: "Etika & Moralitas", 14: "Etika & Moralitas",
    15: "Etika & Moralitas", 17: "Etika & Moralitas", 22: "Etika & Moralitas", 27: "Etika & Moralitas",
    29: "Etika & Moralitas", 34: "Etika & Moralitas", 35: "Etika & Moralitas", 42: "Etika & Moralitas",
    44: "Etika & Moralitas", 50: "Etika & Moralitas", 57: "Etika & Moralitas", 60: "Etika & Moralitas",
    71: "Etika & Moralitas", 75: "Etika & Moralitas", 77: "Etika & Moralitas", 82: "Etika & Moralitas",
    83: "Etika & Moralitas", 84: "Etika & Moralitas", 89: "Etika & Moralitas", 91: "Etika & Moralitas",
    96: "Etika & Moralitas", 97: "Etika & Moralitas", 100: "Etika & Moralitas",
    
    # Identitas Diri & Memori
    2: "Identitas & Memori", 11: "Identitas & Memori", 26: "Identitas & Memori", 30: "Identitas & Memori",
    38: "Identitas & Memori", 46: "Identitas & Memori", 53: "Identitas & Memori", 54: "Identitas & Memori",
    65: "Identitas & Memori", 85: "Identitas & Memori", 88: "Identitas & Memori",
    
    # Epistemologi & Realitas
    1: "Epistemologi & Realitas", 3: "Epistemologi & Realitas", 12: "Epistemologi & Realitas",
    13: "Epistemologi & Realitas", 19: "Epistemologi & Realitas", 28: "Epistemologi & Realitas",
    37: "Epistemologi & Realitas", 41: "Epistemologi & Realitas", 45: "Epistemologi & Realitas",
    48: "Epistemologi & Realitas", 51: "Epistemologi & Realitas", 61: "Epistemologi & Realitas",
    62: "Epistemologi & Realitas", 63: "Epistemologi & Realitas", 66: "Epistemologi & Realitas",
    81: "Epistemologi & Realitas", 86: "Epistemologi & Realitas", 90: "Epistemologi & Realitas",
    98: "Epistemologi & Realitas",
    
    # Filsafat Pikiran & Kesadaran
    21: "Pikiran & Kesadaran", 23: "Pikiran & Kesadaran", 32: "Pikiran & Kesadaran",
    39: "Pikiran & Kesadaran", 68: "Pikiran & Kesadaran", 73: "Pikiran & Kesadaran",
    76: "Pikiran & Kesadaran", 93: "Pikiran & Kesadaran",
    
    # Politik, Hukum & Keadilan
    9: "Politik & Keadilan", 10: "Politik & Keadilan", 33: "Politik & Keadilan",
    36: "Politik & Keadilan", 55: "Politik & Keadilan", 70: "Politik & Keadilan",
    87: "Politik & Keadilan", 92: "Politik & Keadilan", 99: "Politik & Keadilan",
    
    # Logika & Paradoks
    6: "Logika & Paradoks", 16: "Logika & Paradoks", 18: "Logika & Paradoks",
    24: "Logika & Paradoks", 25: "Logika & Paradoks", 47: "Logika & Paradoks",
    49: "Logika & Paradoks", 52: "Logika & Paradoks", 67: "Logika & Paradoks",
    94: "Logika & Paradoks",
    
    # Teologi & Eksistensialisme
    8: "Teologi & Eksistensialisme", 20: "Teologi & Eksistensialisme", 40: "Teologi & Eksistensialisme",
    43: "Teologi & Eksistensialisme", 56: "Teologi & Eksistensialisme", 58: "Teologi & Eksistensialisme",
    59: "Teologi & Eksistensialisme", 64: "Teologi & Eksistensialisme", 69: "Teologi & Eksistensialisme",
    74: "Teologi & Eksistensialisme", 78: "Teologi & Eksistensialisme", 79: "Teologi & Eksistensialisme",
    80: "Teologi & Eksistensialisme", 95: "Teologi & Eksistensialisme"
}

CATEGORY_CONFIG = {
    "Etika & Moralitas": {
        "color": "#B83A24",
        "bg_light": "#FDF4F2",
        "border": "#ECC5BC",
        "desc": "Dilema moral, konsekuensialisme, utilitarianisme, dan kewajiban etis."
    },
    "Identitas & Memori": {
        "color": "#1C5BB8",
        "bg_light": "#F0F5FD",
        "border": "#C2D7F6",
        "desc": "Keberlanjutan diri, memori, raga fisik, kesadaran, dan hakikat pribadi."
    },
    "Epistemologi & Realitas": {
        "color": "#945800",
        "bg_light": "#FDF7F0",
        "border": "#EAD6B8",
        "desc": "Hakikat pengetahuan, persepsi indrawi, skeptisisme, dan kebenaran objektif."
    },
    "Pikiran & Kesadaran": {
        "color": "#0B7A6F",
        "bg_light": "#F0FAF8",
        "border": "#BCE3DE",
        "desc": "Qualia pengalaman batin, zombi filosofis, dan kecerdasan buatan."
    },
    "Politik & Keadilan": {
        "color": "#286D38",
        "bg_light": "#F2FAF4",
        "border": "#BEE0CA",
        "desc": "Keadilan sosial, hak asasi, kebebasan individu, dan kontrak sosial negara."
    },
    "Logika & Paradoks": {
        "color": "#65348E",
        "bg_light": "#F7F2FB",
        "border": "#DCCCEB",
        "desc": "Paradoks nalar, ketaksaan bahasa, struktur deduksi, dan batas rasionalitas."
    },
    "Teologi & Eksistensialisme": {
        "color": "#88381C",
        "bg_light": "#FDF4F0",
        "border": "#ECC8B8",
        "desc": "Eksistensi Tuhan, masalah kejahatan, makna hidup, takdir, dan kefanaan."
    }
}

CURATED_QUIZZES = {
    1: {
        "question": "Jika seluruh pengalaman indrawi berpotensi merupakan ilusi tipuan iblis penipu, apa kepastian paling mendasar yang tidak dapat diragukan?",
        "options": {
            "A": "Keberadaan kesadaran diri sendiri yang sedang berpikir dan meragukan (Cogito Ergo Sum).",
            "B": "Tidak ada satu pun hal yang pasti atau nyata di dunia semesta ini (Skeptisisme Total).",
            "C": "Hukum fisika dan materi di luar tubuh kita tetap pasti nyata secara independen.",
            "D": "Persepsi indrawi pada dasarnya selalu dapat dipercaya secara intuitif tanpa uji nalar."
        },
        "analysis": {
            "A": "Pendekatan Cartesian: Tindakan meragukan itu sendiri merupakan aktivitas berpikir yang membuktikan secara mutlak bahwa sang peragu itu nyata ada.",
            "B": "Skeptisisme Radikal: Menganggap bahwa kepastian apa pun adalah hal yang mustahil digapai manusia.",
            "C": "Realisme Naif: Mengasumsikan dunia material di luar pikiran tidak terpengaruh oleh keraguan perseptual.",
            "D": "Empirisme Tanpa Kritis: Menerima rangsangan indrawi tanpa mempertimbangkan kemungkinan distorsi sensorik."
        }
    },
    2: {
        "question": "Jika mesin teleportasi memindai dan menghancurkan tubuh Anda di Bumi lalu merakit replika identik di Mars, apakah replika itu tetap diri Anda?",
        "options": {
            "A": "Bukan diri Anda yang asli; Anda telah musnah di Bumi dan di Mars hanyalah salinan kloning baru.",
            "B": "Ya, diri Anda tetap sama karena kontinuitas psikologis, ingatan, dan kepribadian terus berlanjut.",
            "C": "Ya, asalkan jiwa metafisik non-materiil berpindah seketika ke wadah tubuh yang baru.",
            "D": "Konsep identitas diri adalah ilusi bahasa; tidak ada 'Aku' sejati yang bertahan atau mati."
        },
        "analysis": {
            "A": "Teori Fisikalis/Somatik: Identitas diri mensyaratkan keberlanjutan fisik dari substansi materiil yang sama.",
            "B": "Teori Psikologis (Derek Parfit/Locke): Identitas personal ditentukan oleh rantai memori dan kesadaran batin.",
            "C": "Dualisme Substansi: Memisahkan eksistensi kesadaran rohani dari materi biologis jasmani.",
            "D": "Anti-Realisme Parfitian: Memandang identitas personal sebagai kesepakatan konvensi linguistik belaka."
        }
    },
    3: {
        "question": "Jika seorang raja di daerah tropis menolak percaya bahwa air dapat membeku menjadi es padat karena belum pernah melihatnya, apakah sikapnya rasional?",
        "options": {
            "A": "Rasional, karena ia menyimpulkan secara logis berdasarkan seluruh bukti empiris yang pernah ia alami.",
            "B": "Irasional, karena ia menolak testimoni dan kesaksian musafir asing yang pernah melihat es.",
            "C": "Irasional, karena hukum fisika alam bekerja universal di seluruh penjuru semesta.",
            "D": "Rasional hanya jika ia segera menguji coba hipotesis pendinginan air di laboratorium."
        },
        "analysis": {
            "A": "Empirisme Humean: Menurut David Hume, menolak klaim luar biasa yang bertentangan dengan seluruh pengalaman hidup sebelumnya adalah langkah epistemik yang wajar.",
            "B": "Epistemologi Kesaksian: Mengakui kepercayaan pada kesaksian orang lain sebagai sumber pengetahuan yang sah.",
            "C": "Universalisme Epistemik: Mengutamakan keteraturan hukum ilmiah di atas pengalaman partikular.",
            "D": "Pragmatisme Verifikasionisme: Menuntut bukti eksperimen langsung sebelum mengambil kesimpulan."
        }
    },
    4: {
        "question": "Apakah perselingkuhan dalam dunia realitas virtual (VR) dapat dinilai sebagai pengkhianatan moral terhadap pasangan di dunia nyata?",
        "options": {
            "A": "Ya, karena niat batin, keterikatan emosional, dan pelanggaran komitmen kepercayaan tetap terjadi secara nyata.",
            "B": "Tidak, karena tidak ada kontak fisik nyata dan tidak ada konsekuensi biologis material.",
            "C": "Tergantung pada apakah pasangan di dunia nyata mengetahui hal tersebut dan merasa tersakiti.",
            "D": "Tidak, dunia virtual adalah ruang eksperimentasi fantasi yang bebas dari batas norma etika konvensional."
        },
        "analysis": {
            "A": "Etika Deontologi & Kebajikan: Moralitas dinilai dari ketulusan niat, integritas janji, dan karakter batin seseorang.",
            "B": "Materialisme Fisik: Membatasi penilaian etis hanya pada interaksi fisik di dunia kasat mata.",
            "C": "Utilitarianisme Konsekuensialis: Menilai keburukan tindakan dari ada atau tidaknya penderitaan yang dirasakan.",
            "D": "Eskapis Virtualisme: Mengisolasi ranah digital sebagai zona non-moral."
        }
    },
    5: {
        "question": "Apakah Max dibenarkan secara moral memakan Priscilla, babi rekayasa genetika yang berhasrat ingin disembelih dan dimakan?",
        "options": {
            "A": "Dibenarkan, karena tidak ada penderitaan dan tindakan itu justru memuaskan hasrat preferensi Priscilla.",
            "B": "Salah secara mutlak, karena merekayasa makhluk hidup untuk dinikmati melanggar martabat alami.",
            "C": "Salah, karena rasa jijik naluriah manusia menandakan adanya kekeliruan moral yang mendasar.",
            "D": "Dibenarkan hanya jika Priscilla disembelih secara higienis tanpa rasa sakit sedikit pun."
        },
        "analysis": {
            "A": "Utilitarianisme Preferensi: Tindakan bermoral adalah tindakan yang memaksimalkan kepuasan preferensi pihak-pihak terkait tanpa penderitaan.",
            "B": "Deontologi & Hak Hewan: Menolak komodifikasi makhluk hidup sebagai sekadar sarana untuk konsumsi manusia.",
            "C": "Moralitas Intuitif (Yuck Factor): Mengandalkan penolakan naluriah sebagai pemandu batas etika.",
            "D": "Welfarisme Hewan: Menitikberatkan aspek teknis bebas rasa sakit."
        }
    },
    8: {
        "question": "Dalam Dilema Euthyphro: Apakah suatu perbuatan itu baik karena dicintai Tuhan, atau dicintai Tuhan karena perbuatan itu memang baik?",
        "options": {
            "A": "Dicintai Tuhan karena perbuatan itu pada hakikatnya memang baik secara objektif dan independen.",
            "B": "Baik semata-mata karena diperintahkan dan dikehendaki oleh Tuhan (Teori Perintah Ilahi).",
            "C": "Kebaikan dan Kehendak Tuhan adalah satu identitas mutlak yang tidak dapat dipisahkan secara analitis.",
            "D": "Konsep kebaikan adalah buatan manusia yang diatribusikan secara retrospektif kepada figur ilahi."
        },
        "analysis": {
            "A": "Realisme Moral Objektif: Standar kebaikan berada di luar otoritas sepihak dan dapat dipahami lewat nalar.",
            "B": "Teori Perintah Ilahi: Moralitas sepenuhnya bersumber dari kedaulatan kehendak Ilahi.",
            "C": "Integralisme Teologis: Menyatukan esensi kebaikan dengan hakikat Tuhan.",
            "D": "Konstruktivisme Humanis: Menjelaskan moralitas sebagai produk evolusi budaya manusia."
        }
    },
    9: {
        "question": "Apakah negara dibenarkan mengawasi seluruh aktivitas dan data warga secara total tanpa henti demi mewujudkan masyarakat bebas kejahatan?",
        "options": {
            "A": "Tidak dibenarkan, karena privasi dan kebebasan sipil adalah hak asasi fundamental yang tidak boleh digadaikan demi keamanan.",
            "B": "Dibenarkan, karena keselamatan jiwa dan ketertiban umum adalah tujuan tertinggi dari pendirian negara.",
            "C": "Dibenarkan hanya bagi warga yang memiliki catatan mencurigakan atau berpotensi melanggar hukum.",
            "D": "Tergantung pada apakah algoritma pengawas dikendalikan secara transparan oleh perwakilan publik."
        },
        "analysis": {
            "A": "Libertarianisme & Hak Asasi: Menolak negara totaliter demi kedaulatan individu.",
            "B": "Otoritarianisme Keamanan (Hobbesian): Mengorbankan kebebasan demi jaminan ketertiban mutlak.",
            "C": "Pragmatisme Hukum Selektif: Menerapkan penegakan bersyarat berbasis profil risiko.",
            "D": "Demokrasi Teknokratis: Menekankan aspek akuntabilitas prosedural institusi pengawas."
        }
    },
    10: {
        "question": "Jika Anda merancang konstitusi masyarakat dari balik Selubung Ketidaktahuan (tanpa tahu apakah Anda lahir kaya, miskin, cerdas, atau difabel), sistem apa yang Anda pilih?",
        "options": {
            "A": "Sistem yang menjamin kebebasan dasar setara dan memaksimalkan kondisi kelompok paling tertinggal (Prinsip Rawls).",
            "B": "Sistem pasar bebas murni di mana keberhasilan ditentukan oleh kompetisi bakat dan keberuntungan individu.",
            "C": "Sistem egalitarian mutlak di mana semua pendapatan dan kekayaan dibagi rata secara paksa.",
            "D": "Sistem meritokrasi aristokrat yang memberi hak lebih kepada mereka yang paling produktif."
        },
        "analysis": {
            "A": "Teori Keadilan John Rawls: Pendekatan maximin rasional untuk meminimalkan dampak terburuk bagi kaum paling rentan.",
            "B": "Libertarianisme Nozickian: Menghargai kepemilikan diri dan pertukaran sukarela.",
            "C": "Egalitarianisme Radikal: Menghapus seluruh diferensiasi materiil.",
            "D": "Meritokrasi Elitis: Mendasarkan distribusi pada kapasitas kontribusi individu."
        }
    },
    11: {
        "question": "Jika seluruh papan kayu Kapal Theseus diganti satu per satu hingga tuntas, lalu kayu bekasnya dirakit kembali menjadi kapal baru, manakah Kapal Theseus asli?",
        "options": {
            "A": "Kapal yang terus diperbaiki (identitas didasarkan pada keberlanjutan fungsi dan riwayat waktu).",
            "B": "Kapal yang dirakit dari kayu-kayu lama (identitas didasarkan pada materi asal pembentuknya).",
            "C": "Keduanya sama-sama memiliki klaim sah atas identitas Kapal Theseus (Identitas Ganda).",
            "D": "Tidak ada satupun; kapal asli telah lenyap begitu mengalami perubahan materi total."
        },
        "analysis": {
            "A": "Teori Kontinuitas Spasiotemporal: Identitas bertahan melalui kelanjutan riwayat dan fungsi organis.",
            "B": "Teori Keaslian Materiil: Identitas terikat pada partikel fisik asalnya.",
            "C": "Pluralisme Ontologis: Mengakui ambiguitas dalam penetapan kriteria identitas benda majemuk.",
            "D": "Nihilisme Mereologis: Menolak bahwa gabungan bagian-bagian membentuk objek tunggal yang abadi."
        }
    },
    17: {
        "question": "Bolehkah menyiksa seorang teroris yang telah ditangkap demi membongkar kode penjinak bom waktu yang akan meledak di kota padat penduduk?",
        "options": {
            "A": "Boleh dan wajib, karena menyelamatkan ribuan nyawa warga tak berdosa jauh lebih penting (Utilitarianisme).",
            "B": "Tidak boleh dalam kondisi apa pun; larangan penyiksaan dan hak martabat manusia bersifat mutlak (Deontologi).",
            "C": "Boleh hanya sebagai tindakan darurat luar biasa, namun pelaku penyiksaan tetap harus diadili secara hukum.",
            "D": "Serahkan pada keputusan nurani petugas lapangan tanpa perlu ada pedoman moral universal."
        },
        "analysis": {
            "A": "Utilitarianisme Tindakan: Menghitung nilai moral murni dari neraca jumlah korban yang diselamatkan.",
            "B": "Deontologi Hak Asasi Kantian: Menolak perlakuan terhadap manusia semata sebagai alat/sarana.",
            "C": "Pragmatisme Tangan Kotor: Mengakui tragedi moral di mana hukum darurat dilanggar demi mencegah bencana lebih besar.",
            "D": "Partikularisme Etis: Menolak prinsip moral umum dalam situasi ekstrem."
        }
    },
    22: {
        "question": "Di sekoci penyelamat yang kelebihan beban dan hampir tenggelam, apakah dibenarkan melempar sebagian penumpang ke laut agar penumpang lainnya selamat?",
        "options": {
            "A": "Dibenarkan, demi meminimalkan total korban jiwa dibanding membiarkan semua orang tenggelam (Konsekuensialisme).",
            "B": "Tidak dibenarkan, karena membunuh orang yang tidak bersalah secara sengaja adalah kejahatan moral mutlak.",
            "C": "Hanya dibenarkan jika pemilihan orang yang dikorbankan dilakukan melalui undian yang adil dan transparan.",
            "D": "Hanya dibenarkan jika yang dikorbankan adalah mereka yang sukarela mengorbankan diri demi orang lain."
        },
        "analysis": {
            "A": "Utilitarianisme Ekstrem: Prioritas utama adalah memaksimalkan jumlah penyintas.",
            "B": "Absolutisme Hak Hidup: Tiap nyawa berhak untuk tidak dibunuh secara sengaja.",
            "C": "Keadilan Prosedural: Memberikan peluang yang setara bagi setiap orang melalui mekanisme acak.",
            "D": "Etika Altruisme Heroik: Menghormati pengorbanan diri sukarela tanpa paksaan eksternal."
        }
    },
    39: {
        "question": "Jika seseorang dalam ruangan tertutup mampu membalas aksara Mandarin dengan sempurna hanya dengan mencocokkan buku aturan simbol, apakah ia sungguh mengerti bahasa Mandarin?",
        "options": {
            "A": "Tidak mengerti sama sekali; ia hanya memanipulasi simbol sintaksis tanpa pemahaman makna semantik (Searle).",
            "B": "Mengerti, karena sistem ruangan dan buku aturan secara keseluruhan berhasil menghasilkan komunikasi fungsional.",
            "C": "Mengerti, karena dalam sains pemahaman didefinisikan murni dari kemampuan memberikan output yang benar.",
            "D": "Pertanyaan ini keliru, karena konsep pemahaman batin tidak dapat diukur secara objektif."
        },
        "analysis": {
            "A": "Argumen Kamar Mandarin John Searle: Menunjukkan bahwa komputasi simbol sintaksis tidak pernah sama dengan kesadaran semantik.",
            "B": "Teori Sistem Komputasi (Fungsionalisme): Menganggap pemahaman berada pada level sistem terintegrasi.",
            "C": "Behaviorisme Operasional: Menyamakan pemahaman dengan kinerja perilaku teramati.",
            "D": "Eliminativisme Materialis: Mengabaikan konsep mental internal yang subjektif."
        }
    },
    89: {
        "question": "Sebuah lori meluncur ke arah 5 pekerja. Anda dapat menarik tuas wesel untuk mengalihkannya ke jalur samping di mana lori akan menewaskan 1 pekerja. Apa tindakan yang tepat?",
        "options": {
            "A": "Tarik tuas, karena menyelamatkan 5 nyawa dengan mengorbankan 1 nyawa menghasilkan dampak terbaik.",
            "B": "Jangan tarik tuas; membunuh 1 orang secara sengaja bersalah secara moral dibanding membiarkan takdir berjalan.",
            "C": "Hanya tarik tuas jika Anda mengenal para pekerja yang terancam di jalur utama.",
            "D": "Keputusan moral apa pun dalam situasi ini sama-sama cacat karena tidak ada pilihan yang benar."
        },
        "analysis": {
            "A": "Utilitarianisme Klasik: Menilai kebaikan dari net jumlah nyawa yang diselamatkan.",
            "B": "Doktrin Efek Ganda / Deontologi: Membedakan secara moral antara tindakan sengaja membunuh versus membiarkan bahaya terjadi.",
            "C": "Etika Kepedulian Partikular: Memprioritaskan ikatan relasi pribadi.",
            "D": "Tragisme Nihilistik: Memandang dilema moral sebagai kebuntuan etis tanpa solusi objektif."
        }
    },
    98: {
        "question": "Jika ada Mesin Pengalaman yang mampu mensimulasikan segala kenikmatan, cinta, dan kesuksesan hidup secara sempurna tanpa Anda tahu itu ilusi, maukah Anda masuk seumur hidup?",
        "options": {
            "A": "Mau, karena kebahagiaan dan kepuasan batin adalah tujuan utama dan paling berharga dalam hidup manusia.",
            "B": "Tolak, karena manusia menginginkan kontak nyata dengan realitas objektif dan melakukan hal yang sungguh nyata (Nozick).",
            "C": "Mau, asalkan diizinkan untuk sesekali bangun dan memeriksa kondisi dunia nyata.",
            "D": "Tolak, karena hanya melalui rasa sakit dan perjuangan dunia nyatalah hidup memiliki makna."
        },
        "analysis": {
            "A": "Hedonisme Filosofis: Menempatkan rasa senang/kebahagiaan sebagai nilai intrinsik tertinggi.",
            "B": "Argumen Robert Nozick: Menolak hedonisme murni; manusia peduli akan keaslian eksistensi (being someone and doing things).",
            "C": "Hedonisme Moderat Terbuka: Mencari kompromi antara kenyamanan virtual dan kepastian realitas.",
            "D": "Eksistensialisme / Stoisisme: Menilai pembentukan karakter melalui konfrontasi dengan realitas autentik."
        }
    }
}

def generate_dynamic_quiz(num, title, category, scenario_paras, commentary_paras):
    if num in CURATED_QUIZZES:
        return CURATED_QUIZZES[num]
        
    if category == 'Etika & Moralitas':
        q = f'Dalam skenario \"{title}\", bagaimana Anda menilai timbangan moral atas pilihan tindakan yang dihadapi?'
        opts = {
            'A': 'Pilihlah tindakan yang menghasilkan konsekuensi paling bermanfaat bagi sebanyak mungkin pihak (Utilitarianisme).',
            'B': 'Pegang teguh prinsip kewajiban moral mutlak dan hak asasi tanpa kompromi (Deontologi Kantian).',
            'C': 'Pertimbangkan motivasi batiniah, kebajikan karakter, dan integritas pribadi sang pelaku (Etika Kebajikan).',
            'D': 'Nilai moral tindakan ini bersifat kontekstual dan relatif terhadap tradisi norma sosial (Relativisme Etis).'
        }
        ans = {
            'A': 'Perspektif Utilitarianisme: Menimbang moralitas dari neraca dampak agregat dan kebahagiaan total.',
            'B': 'Perspektif Deontologi: Menekankan larangan moral universal yang tidak boleh dilanggar demi tujuan apa pun.',
            'C': 'Perspektif Etika Kebajikan: Menyoroti pembentukan karakter moral yang luhur dan keutamaan budi.',
            'D': 'Perspektif Relativisme: Memandang kebenaran etis sebagai konvensi yang bergantung pada kultur.'
        }
    elif category == 'Identitas & Memori':
        q = f'Terkait persoalan eksistensial dalam \"{title}\", apa faktor penentu utama yang menjaga keutuhan identitas diri seseorang?'
        opts = {
            'A': 'Keberlanjutan kesadaran psikologis, rangkaian memori masa lalu, dan karakter batin yang berkesinambungan.',
            'B': 'Keutuhan materi fisik raga biologis dan kontinuitas organisme tubuh yang sama sepanjang waktu.',
            'C': 'Identitas diri adalah kesatuan jiwa rohani non-materiil yang mandiri dari perubahan jasmani.',
            'D': 'Konsep diri adalah ilusi konvensional; manusia terus berubah tanpa ada substansi inti yang tetap.'
        }
        ans = {
            'A': 'Kriteria Psikologis (John Locke): Memori dan kesadaran diri adalah fondasi keberlanjutan personal.',
            'B': 'Kriteria Biologis/Somatis (Animalisme): Identitas diri terikat pada keberlanjutan organisme fisik.',
            'C': 'Dualisme Pikiran-Tubuh (Cartesian): Mengidentifikasi diri dengan jiwa metafisik.',
            'D': 'Pandangan Bundel Hume: Menolak adanya Aku yang mandiri dan permanen.'
        }
    elif category == 'Epistemologi & Realitas':
        q = f'Menghadapi problem keraguan dan realitas dalam \"{title}\", bagaimana cara kita dapat memastikan kebenaran klaim pengetahuan?'
        opts = {
            'A': 'Melalui analisis nalar kritis, deduksi logis, dan pembuktian prinsip dasar yang aksiomatis (Rasionalisme).',
            'B': 'Melalui observasi empiris, data indrawi, dan uji eksperimen langsung yang terukur (Empirisme).',
            'C': 'Kita harus menunda penilaian karena semua persepsi indrawi rentan terhadap ilusi dan bias (Skeptisisme).',
            'D': 'Kebenaran diukur dari kegunaan praktis dan keberhasilan penerapannya dalam kehidupan nyata (Pragmatisme).'
        }
        ans = {
            'A': 'Rasionalisme: Menjadikan akal budi murni sebagai sumber kepastian pengetahuan tertinggi.',
            'B': 'Empirisme: Mengutamakan data pengalaman indrawi sebagai fondasi verifikasi kebenaran.',
            'C': 'Skeptisisme Metodologis: Menguji batas kepastian dengan meragukan setiap klaim tanpa bukti mutlak.',
            'D': 'Pragmatisme Epistemik: Menilai kebenaran gagasan dari dampak operasional yang dihasilkannya.'
        }
    elif category == 'Pikiran & Kesadaran':
        q = f'Mengenai hakikat pikiran dan kesadaran dalam \"{title}\", apa esensi sejati dari pengalaman subjektif (qualia) manusia?'
        opts = {
            'A': 'Kesadaran adalah proses biologis dan neurokimia fisik murni di dalam jaringan otak manusia (Fisikalisme).',
            'B': 'Pengalaman kualitatif subjektif batiniah tidak dapat direduksi semata menjadi reaksi materi fisik (Anti-Reduksionisme).',
            'C': 'Pikiran diidentifikasi dari pola pemrosesan informasi dan fungsi komputasi yang dapat direplikasi (Fungsionalisme).',
            'D': 'Kesadaran adalah properti dasar yang meresap di seluruh tingkatan materi alam semesta (Panpsikisme).'
        }
        ans = {
            'A': 'Materialisme / Teori Identitas: Menjelaskan fenomena mental sebagai aktivitas saraf material.',
            'B': 'Dualisme Properti (Qualia): Mempertahankan keunikan rasa mengalami yang tidak terjelaskan sains fisik murni.',
            'C': 'Fungsionalisme Komputasional: Menganggap pikiran sebagai perangkat lunak yang dijalankan oleh otak.',
            'D': 'Panpsikisme: Mengasumsikan unsur kesadaran terkandung dalam blok pembangun fundamental alam semesta.'
        }
    elif category == 'Politik & Keadilan':
        q = f'Dalam menata relasi kekuasaan dan hukum pada skenario \"{title}\", prinsip mana yang paling utama untuk ditegakkan?'
        opts = {
            'A': 'Perlindungan maksimal terhadap hak asasi, kebebasan individu, dan kepemilikan pribadi tanpa campur tangan berlebih.',
            'B': 'Pemerataan keadilan distributif demi melindungi dan mengangkat martabat kelompok masyarakat paling rentan.',
            'C': 'Ketaatan mutlak pada supremasi hukum dan stabilitas negara demi mencegah anarki kekacauan publik.',
            'D': 'Konsensus musyawarah demokratis partisipatif di mana seluruh warga memiliki hak suara setara.'
        }
        ans = {
            'A': 'Libertarianisme Klasik: Menempatkan kemerdekaan individu di atas kontrol koersif negara.',
            'B': 'Sosialisme Demokratis / Keadilan Distributif: Menuntut intervensi negara demi keadilan ekonomi.',
            'C': 'Realisme Politik / Legalisme: Mengutamakan ketertiban institusional dan stabilitas hukum.',
            'D': 'Demokrasi Deliberatif: Mengakar pada legitimasi musyawarah warga negara.'
        }
    elif category == 'Logika & Paradoks':
        q = f'Bagaimana strategi nalar paling tajam untuk mengurai paradoks atau dilema keputusan dalam \"{title}\"?'
        opts = {
            'A': 'Periksa premis dasar secara cermat guna menemukan kekeliruan asumsi atau kategori yang tersembunyi.',
            'B': 'Terapkan aturan formal logika simbolik secara ketat tanpa terdistorsi oleh intuisi bahasa sehari-hari.',
            'C': 'Akui bahwa bahasa manusia memiliki batas ketaksaan yang tidak dapat disederhanakan secara biner.',
            'D': 'Gunakan pendekatan probabilitas matematis untuk menentukan pilihan keputusan dengan ekspektasi nilai tertinggi.'
        }
        ans = {
            'A': 'Analisis Konseptual: Mengidentifikasi kerancuan kategori pada asumsi awal.',
            'B': 'Logika Formal: Membedah validitas struktur silogisme dan relasi deduktif.',
            'C': 'Filsafat Bahasa (Wittgenstein): Menyoroti jebakan ketaksaan tata bahasa alami.',
            'D': 'Teori Keputusan Rasional: Menghitung utilitas harapan matematis dalam kondisi ketidakpastian.'
        }
    else:
        q = f'Berhadapan dengan pertanyaan eksistensial dalam \"{title}\", bagaimana manusia semestinya memaknai keberadaan dan takdirnya?'
        opts = {
            'A': 'Makna hidup tidak diberikan sejak lahir, melainkan diciptakan secara otentik melalui kebebasan pilihan kita sendiri.',
            'B': 'Hidup memiliki tujuan intrinsik dan rancangan luhur yang telah digariskan oleh tatanan Ilahi semesta.',
            'C': 'Dunia pada hakikatnya absurd dan hampa makna, namun manusia dapat menghadapinya dengan penerimaan tabah.',
            'D': 'Makna hidup ditemukan dalam dedikasi etis untuk melayani sesama manusia dan merawat kehidupan bersama.'
        }
        ans = {
            'A': 'Eksistensialisme (Sartre/Camus): Eksistensi mendahului esensi; kebebasan memikul tanggung jawab makna.',
            'B': 'Teleologi / Teisme Klasik: Menemukan makna dalam tujuan adikodrati Sang Pencipta.',
            'C': 'Absurdisme / Stoisisme: Merangkul realitas absurditas tanpa keputusasaan.',
            'D': 'Humanisme Etis: Menambatkan makna eksistensi pada solidaritas kemanusiaan.'
        }
        
    return {
        'question': q,
        'options': opts,
        'analysis': ans
    }

def clean_paragraphs(text):
    if not text:
        return []
    raw_blocks = [b.strip() for b in re.split(r'\n\s*\n', text) if b.strip()]
    paras = []
    for b in raw_blocks:
        cleaned = ' '.join(b.split())
        if cleaned:
            paras.append(cleaned)
    return paras

def parse_markdown_files():
    files = sorted(glob.glob('thought_experiments_id/[0-9][0-9][0-9]-*.md'))
    with open('translation_state/manifest.json', 'r', encoding='utf-8') as f:
        manifest = json.load(f)
        
    manifest_by_id = {item['id']: item for item in manifest.get('items', [])}
    experiments = []
    
    for fpath in files:
        with open(fpath, 'r', encoding='utf-8') as f:
            raw = f.read()
            
        lines = [line.strip() for line in raw.split('\n')]
        first_line = lines[0] if lines else ''
        m = re.match(r'#\s*(\d+)\.\s*(.+)', first_line)
        num_str = m.group(1) if m else '000'
        num = int(num_str) if num_str.isdigit() else 0
        id_title = m.group(2).strip() if m else ''
        
        slug = os.path.splitext(os.path.basename(fpath))[0]
        man_item = manifest_by_id.get(f'{num:03d}', {})
        en_title = man_item.get('en_title', id_title)
        
        parts = re.split(r'\n\s*---\s*\n', raw)
        body_text = ''
        if len(parts) >= 2:
            body_text = parts[1]
            
        source = ''
        source_m = re.search(r'>\s*\*\*Sumber:\*\*\s*(.+)', body_text)
        if not source_m and len(parts) >= 3:
            source_m = re.search(r'>\s*\*\*Sumber:\*\*\s*(.+)', parts[2])
            
        if source_m:
            source = source_m.group(1).strip()
            
        scenario_text = ''
        commentary_text = ''
        
        if '> **Sumber:**' in body_text:
            s_parts = body_text.split('> **Sumber:**')
            scenario_text = s_parts[0].strip()
            comm_after = s_parts[1].split('\n', 1)
            if len(comm_after) > 1:
                commentary_text = comm_after[1].strip()
            else:
                commentary_text = ''
        else:
            all_paras = clean_paragraphs(body_text)
            if len(all_paras) <= 3:
                scenario_text = '\n\n'.join(all_paras)
            else:
                scenario_text = '\n\n'.join(all_paras[:2])
                commentary_text = '\n\n'.join(all_paras[2:])
                
        see_also = []
        see_also_match = re.search(r'###\s*Lihat Juga\s*\n([\s\S]*?)(?:\n---|\Z)', raw)
        if see_also_match:
            sa_block = see_also_match.group(1)
            for sa_m in re.finditer(r'-\s*\[(\d+)\.\s*([^\]]+)\]\(([^)]+)\)', sa_block):
                sa_num = int(sa_m.group(1))
                sa_title = sa_m.group(2).strip()
                sa_target = sa_m.group(3).strip()
                sa_slug = sa_target.replace('.md', '').replace('.html', '')
                see_also.append({
                    'num': sa_num,
                    'id': f'{sa_num:03d}',
                    'title': sa_title,
                    'slug': sa_slug
                })
                
        category = CATEGORY_MAP.get(num, 'Etika & Moralitas')
        word_count = len(raw.split())
        est_minutes = max(2, round(word_count / 160))
        
        scen_paras = clean_paragraphs(scenario_text)
        comm_paras = clean_paragraphs(commentary_text)
        excerpt = scen_paras[0] if scen_paras else ''
        if len(excerpt) > 175:
            excerpt = excerpt[:175].rsplit(' ', 1)[0] + '...'
            
        quiz_data = generate_dynamic_quiz(num, id_title, category, scen_paras, comm_paras)
        
        experiments.append({
            'num': num,
            'id': f'{num:03d}',
            'title': id_title,
            'en_title': en_title,
            'slug': slug,
            'category': category,
            'category_info': CATEGORY_CONFIG[category],
            'source': source,
            'scenario_paras': scen_paras,
            'commentary_paras': comm_paras,
            'see_also': see_also,
            'reading_time': f'{est_minutes} mnt',
            'word_count': word_count,
            'excerpt': excerpt,
            'quiz': quiz_data
        })
        
    return experiments

def build():
    experiments = parse_markdown_files()
    print(f'Loaded {len(experiments)} thought experiments.')
    os.makedirs('thought_experiments_id_html', exist_ok=True)
    with open('thought_experiments_id_html/experiments_data.json', 'w', encoding='utf-8') as f:
        json.dump(experiments, f, indent=2, ensure_ascii=False)
    print('Exported experiments_data.json successfully with 4-option quizzes.')
    return experiments

if __name__ == '__main__':
    build()
