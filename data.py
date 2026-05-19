# ==========================================
# FILE: data.py
# DATABASE LOKAL ITIL 4 UPA-TIK UNSRAT
# ==========================================

variabel_dict = {
    "Architecture Management": {
        "mean": 4.15,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Mengukur sejauh mana UPA-TIK memiliki standar arsitektur jaringan dan sistem yang terdokumentasi serta dipatuhi oleh seluruh tim teknis.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa praktik arsitektur TI telah memiliki standar, pedoman, dan dokumen perencanaan yang terdefinisi. Namun, pengendalian kepatuhan terhadap standar arsitektur belum sepenuhnya diukur dan dipantau secara konsisten.",
        "makna_gap_aktual": "Gap Level 1 menunjukkan bahwa prosedur dan dokumen arsitektur sudah tersedia, tetapi belum didukung mekanisme pengukuran kepatuhan, dokumentasi teknis yang konsisten, dan fungsi QA independen untuk mencapai Level 4 (Managed).",
        "rekomendasi": "1. Integrasi kewajiban dokumentasi teknis ke dalam alur kerja GitLab.\n2. Penerapan fungsi Quality Assurance (QA) atau cross-testing sebelum rilis produksi.\nKPI Target: 100% rilis aplikasi melewati review QA independen.",
        "bukti": [
            "A1: Keterlibatan perencanaan arsitektur tervalidasi melalui Dokumen Perencanaan Portal INSPIRE.",
            "A2: Standar arsitektur tervalidasi melalui Pedoman Standar Infrastruktur Jaringan dan Pedoman Standar Desain Aplikasi Berbasis Web."
        ],
        "file_bukti": [
            {
                "label": "A1 - Keterlibatan Perencanaan Arsitektur",
                "preview": "bukti_files/am/a1.png",
                "dokumen": [
                    "bukti_files/am/Dokumen_Perencanaan_Portal_INSPIRE_UNSRAT.pdf"
                ]
            },
            {
                "label": "A2 - Standar Arsitektur TI",
                "preview": "bukti_files/am/a2.png",
                "dokumen": [
                    "bukti_files/am/PEDOMAN STANDAR DESAIN APLIKASI BERBASIS WEB Fin.pdf"
                ]
            }
        ]
    },

    "Continual Improvement": {
        "mean": 4.10,
        "maturity_level": 4,
        "gap_level": 0,
        "status_kesenjangan": "Target Tercapai",
        "interpretasi": "Managed",
        "makna_variabel": "Mengevaluasi keberadaan proses pemantauan, evaluasi, dan dokumentasi peningkatan layanan TI secara berkesinambungan.",
        "makna_level_aktual": "Level 4 (Managed) menunjukkan bahwa proses evaluasi dan perbaikan layanan telah didukung oleh pengukuran berbasis data, laporan evaluasi, dan rencana tindak lanjut yang terdokumentasi.",
        "makna_gap_aktual": "Gap Level 0 menunjukkan bahwa praktik ini telah memenuhi target Level 4 (Managed) berdasarkan hasil triangulasi data.",
        "rekomendasi": "1. Integrasi survei kepuasan real-time pada sistem E-Lapor setelah tiket ditutup.\n2. Digitalisasi Continual Improvement Register (CIR) ke dalam dashboard atau sistem manajemen kerja.\nKPI Target: >80% inisiatif CIR terselesaikan setiap kuartal.",
        "bukti": [
            "CI1: Evaluasi kinerja layanan tervalidasi melalui Laporan Evaluasi Layanan TIK dan survei kepuasan pengguna.",
            "CI2: Inisiatif perbaikan terdokumentasi melalui dokumen Kesimpulan Perbaikan Layanan dan Rencana Tindak Lanjut."
        ],
        "file_bukti": [
            {
                "label": "CI1 - Evaluasi Kinerja Layanan",
                "preview": "bukti_files/ci/ci1.png",
                "dokumen": [
                    "bukti_files/ci/Laporan Evaluasi Layanan TIK Fin.pdf"
                ]
            },
            {
                "label": "CI2 - Dokumentasi Inisiatif Perbaikan",
                "preview": "bukti_files/ci/ci2.png",
                "dokumen": [
                    "bukti_files/ci/Kesimpulan Perbaikan Layanan dan Rencana Tindak Lanjut Fin.pdf"
                ]
            }
        ]
    },

    "Information Security Management": {
        "mean": 4.05,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Menilai penerapan regulasi keamanan informasi, perlindungan data sensitif, serta prosedur respons terhadap insiden keamanan siber.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa UPA-TIK telah memiliki kebijakan dan SOP keamanan informasi yang terdokumentasi.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena pengendalian keamanan belum sepenuhnya didukung oleh SDM khusus keamanan siber dan mekanisme monitoring keamanan yang berkelanjutan.",
        "rekomendasi": "1. Penunjukan PIC atau staf khusus keamanan informasi.\n2. Pelatihan dan sertifikasi keamanan siber bagi staf teknis.\n3. Integrasi sistem monitoring keamanan atau SIEM.\nKPI Target: rata-rata waktu deteksi ancaman (MTTD) < 5 menit.",
        "bukti": [
            "IS1: Kebijakan keamanan informasi tervalidasi melalui dokumen Kebijakan Keamanan Informasi.",
            "IS2: Prosedur respons insiden tervalidasi melalui SOP Penanganan Insiden Keamanan TI."
        ],
        "file_bukti": [
            {
                "label": "IS1 - Kebijakan Keamanan Informasi",
                "preview": "bukti_files/is/is1.png",
                "dokumen": [
                    "bukti_files/is/Kebijakan Keamanan Informasi_Fin.pdf"
                ]
            },
            {
                "label": "IS2 - SOP Penanganan Insiden Keamanan TI",
                "preview": "bukti_files/is/is2.png",
                "dokumen": [
                    "bukti_files/is/SOP PENANGANAN INSIDEN KEAMANAN TI.pdf"
                ]
            }
        ]
    },

    "Knowledge Management": {
        "mean": 4.10,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Menilai pengelolaan aset pengetahuan teknis, sentralisasi dokumentasi, dan mekanisme transfer pengetahuan antar staf TI.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa UPA-TIK telah memiliki media penyimpanan dokumentasi dan catatan panduan kerja yang terdefinisi.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena dokumentasi teknis dan knowledge base belum sepenuhnya terpusat, konsisten, dan dimanfaatkan sebagai dasar penyelesaian masalah secara sistematis.",
        "rekomendasi": "1. Mewajibkan pencatatan resolusi sebelum tiket ditutup.\n2. Sentralisasi aset pengetahuan ke repositori resmi.\n3. Integrasi knowledge base dengan sistem ticketing.\nKPI Target: pertumbuhan artikel KEDB baru setiap bulan.",
        "bukti": [
            "KM1: Basis pengetahuan tervalidasi melalui media penyimpanan dokumentasi.",
            "KM2: Panduan kerja tervalidasi melalui catatan internal panduan kerja."
        ],
        "file_bukti": [
            {
                "label": "KM1 - Media Penyimpanan Dokumentasi",
                "preview": "bukti_files/km/km1.png",
                "dokumen": [
                    "bukti_files/km/Media Penyimpanan Dokuimentasi.pdf"
                ]
            },
            {
                "label": "KM2 - Catatan Internal Panduan Kerja",
                "preview": "bukti_files/km/km2.png",
                "dokumen": [
                    "bukti_files/km/CATATAN INTERNAL PANDUAN KERJA .pdf"
                ]
            }
        ]
    },

    "Measurement & Reporting": {
        "mean": 4.18,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Mengukur implementasi pelaporan kinerja TI kepada pimpinan berdasarkan indikator kinerja yang objektif.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa format pelaporan, indikator kinerja, dan laporan kepada pimpinan sudah terdokumentasi.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena sumber data operasional untuk pelaporan belum sepenuhnya ditarik otomatis dari sistem layanan, sehingga masih bergantung pada rekap manual.",
        "rekomendasi": "1. Otomatisasi penarikan data metrik dari sistem E-Lapor atau ITSM.\n2. Pembangunan dashboard kinerja real-time untuk pimpinan.\nKPI Target: >90% laporan kinerja diekspor otomatis dari sistem layanan.",
        "bukti": [
            "MR1: Indikator kinerja tervalidasi melalui Daftar Indikator Kinerja Layanan.",
            "MR2: Pelaporan kepada pimpinan tervalidasi melalui Notulen Pelaporan Internal dan laporan kinerja TI."
        ],
        "file_bukti": [
            {
                "label": "MR1 - Daftar Indikator Kinerja Layanan",
                "preview": "bukti_files/mr/mr1.png",
                "dokumen": [
                    "bukti_files/mr/DAFTAR INDIKATOR KINERJA LAYANAN .pdf"
                ]
            },
            {
                "label": "MR2 - Notulen Pelaporan Internal",
                "preview": "bukti_files/mr/mr2.png",
                "dokumen": [
                    "bukti_files/mr/NOTULEN PELAPORAN INTERNAL .pdf"
                ]
            }
        ]
    },

    "Organizational Change Management": {
        "mean": 4.30,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Menilai kesiapan organisasi dalam merencanakan, mengomunikasikan, dan melatih pengguna ketika terdapat perubahan sistem atau layanan baru.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa proses perubahan telah direncanakan, dikomunikasikan, dan didukung dengan materi pelatihan.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena belum tersedia mekanisme pengukuran pasca-perubahan, seperti survei adopsi pengguna atau evaluasi efektivitas pelatihan secara kuantitatif.",
        "rekomendasi": "1. Pelaksanaan survei adopsi pengguna 1–2 minggu setelah perubahan sistem.\n2. Penyusunan laporan pasca-perubahan berbasis metrik.\nKPI Target: pengukuran User Adoption Rate setelah peluncuran sistem baru.",
        "bukti": [
            "OCM1: Perubahan direncanakan dan dikomunikasikan melalui Rencana Perubahan Layanan IT INSPIRE.",
            "OCM2: Dukungan pelatihan tervalidasi melalui Materi Pelatihan Pengisian Nilai INSPIRE dan catatan sosialisasi."
        ],
        "file_bukti": [
            {
                "label": "OCM1 - Rencana Perubahan Layanan IT INSPIRE",
                "preview": "bukti_files/ocm/ocm1.png",
                "dokumen": [
                    "bukti_files/ocm/Rencana_Perubahan_Layanan_IT_INSPIRE.pdf"
                ]
            },
            {
                "label": "OCM2 - Materi Pelatihan Pengisian Nilai INSPIRE",
                "preview": "bukti_files/ocm/ocm2.png",
                "dokumen": [
                    "bukti_files/ocm/Materi_Pelatihan_Pengisian_Nilai_INSPIRE.pdf"
                ]
            }
        ]
    },

    "Portfolio Management": {
        "mean": 4.10,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Mengevaluasi kemampuan UPA-TIK dalam memetakan, mengelola, mengevaluasi, dan menyelaraskan layanan TI dengan kebutuhan strategis universitas.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa daftar layanan dan evaluasi portofolio telah terdokumentasi.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena proses pengusulan dan pemantauan layanan baru masih banyak dilakukan secara manual melalui rapat atau instruksi langsung.",
        "rekomendasi": "1. Digitalisasi alur pengusulan layanan TI.\n2. Penerapan standar business case sebelum layanan baru disetujui.\nKPI Target: seluruh usulan layanan baru terdokumentasi melalui form digital dan memiliki justifikasi nilai manfaat.",
        "bukti": [
            "PFM1: Daftar dan evaluasi layanan tervalidasi melalui Dokumen Evaluasi Layanan.",
            "PFM2: Perencanaan layanan tervalidasi melalui dokumen Perencanaan Layanan."
        ],
        "file_bukti": [
            {
                "label": "PFM1 - Dokumen Evaluasi Layanan",
                "preview": "bukti_files/pfm/pfm1.png",
                "dokumen": [
                    "bukti_files/pfm/DOKUMEN EVALUASI LAYANAN.pdf"
                ]
            },
            {
                "label": "PFM2 - Perencanaan Layanan",
                "preview": "bukti_files/pfm/pfm2.png",
                "dokumen": [
                    "bukti_files/pfm/Perencanaan-Layanan.pdf"
                ]
            }
        ]
    },

    "Project Management": {
        "mean": 4.08,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Menilai pengelolaan proyek TI dari aspek perencanaan, pembagian pekerjaan, pemantauan progres, risiko, dan sumber daya.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa proyek strategis telah memiliki rencana, timeline, WBS, dan laporan progres yang terdokumentasi.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena penggunaan tools manajemen proyek belum merata untuk semua skala proyek dan pengadaan sumber daya masih bersifat reaktif.",
        "rekomendasi": "1. Mewajibkan penggunaan tools proyek seperti Jira atau Trello untuk seluruh skala proyek.\n2. Mengintegrasikan durasi pengadaan perangkat ke dalam timeline proyek.\nKPI Target: penurunan schedule variance pada pengerjaan proyek.",
        "bukti": [
            "PM1: Perencanaan proyek tervalidasi melalui Rencana Proyek dan Timeline INSPIRE OBE.",
            "PM2: Pemantauan proyek tervalidasi melalui Laporan Progres Proyek dan Monitoring."
        ],
        "file_bukti": [
            {
                "label": "PM1 - Rencana Proyek dan Timeline INSPIRE OBE",
                "preview": "bukti_files/pm/pm1.png",
                "dokumen": [
                    "bukti_files/pm/Rencana_Proyek_dan_Timeline_INSPIRE_OBE.pdf"
                ]
            },
            {
                "label": "PM2 - Laporan Progres Proyek dan Monitoring",
                "preview": "bukti_files/pm/pm2.png",
                "dokumen": [
                    "bukti_files/pm/Laporan_Progres_Proyek_dan_Monitoring_INSPIRE_OBE.pdf"
                ]
            }
        ]
    },

    "Relationship Management": {
        "mean": 4.22,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Mengukur pengelolaan hubungan, komunikasi, dan tindak lanjut umpan balik antara UPA-TIK dan pengguna layanan.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa mekanisme komunikasi layanan dan tindak lanjut keluhan telah terdokumentasi.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena komunikasi layanan masih banyak bergantung pada kanal informal seperti WhatsApp, sehingga metrik hubungan dan kepuasan belum otomatis terukur.",
        "rekomendasi": "1. Penegakan kanal resmi seperti E-Lapor sebagai jalur utama keluhan.\n2. Otomatisasi notifikasi progres tiket kepada pengguna.\nKPI Target: 100% keluhan tercatat melalui kanal resmi dan indeks kepuasan pengguna terpantau.",
        "bukti": [
            "RM1: Mekanisme komunikasi tervalidasi melalui dokumen Mekanisme Komunikasi Layanan.",
            "RM2: Tindak lanjut keluhan tervalidasi melalui Dokumen Keluhan, Saran, dan Tindak Lanjut."
        ],
        "file_bukti": [
            {
                "label": "RM1 - Mekanisme Komunikasi Layanan",
                "preview": "bukti_files/rlm/rlm1.png",
                "dokumen": [
                    "bukti_files/rlm/MEKANISME KOMUNIKASI LAYANAN DAN CATATAN KOMUNIKASI.pdf"
                ]
            },
            {
                "label": "RM2 - Dokumen Keluhan, Saran, dan Tindak Lanjut",
                "preview": "bukti_files/rlm/rlm2.png",
                "dokumen": [
                    "bukti_files/rlm/DOKUMEN KELUHAN SARAN DAN TINDAK LANJUT.pdf"
                ]
            }
        ]
    },

    "Risk Management": {
        "mean": 4.08,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Menilai kapabilitas UPA-TIK dalam mengidentifikasi, mendokumentasikan, memantau, dan memitigasi risiko TI.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa risiko TI telah diidentifikasi dan didokumentasikan dalam risk register.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena mitigasi risiko masih bersifat reaktif, khususnya pada kapasitas layanan dan ketersediaan perangkat cadangan.",
        "rekomendasi": "1. Penyusunan SOP manajemen kapasitas untuk lonjakan layanan.\n2. Penyediaan buffer stock perangkat kritis.\n3. Integrasi pemantauan risiko dengan dashboard operasional.\nKPI Target: ketersediaan suku cadang kritis untuk server/jaringan mencapai 100%.",
        "bukti": [
            "RISK1: Identifikasi risiko tervalidasi melalui IT Risk Register.",
            "RISK2: Pemantauan risiko tervalidasi melalui mekanisme AMI dan tinjauan manajemen."
        ],
        "file_bukti": [
            {
                "label": "RISK1 - IT Risk Register",
                "preview": "bukti_files/risk/risk1.png",
                "dokumen": [
                    "bukti_files/risk/RISK MANAGEMENT.pdf"
                ]
            },
            {
                "label": "RISK2 - Pemantauan Risiko",
                "preview": "bukti_files/risk/risk2.png",
                "dokumen": [
                    "bukti_files/risk/RISK MANAGEMENT.pdf"
                ]
            }
        ]
    },

    "Financial Management": {
        "mean": 4.20,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Menilai pengelolaan anggaran TI, pemisahan alokasi belanja, dan evaluasi kelayakan investasi TI.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa penganggaran TI telah memiliki dokumen anggaran dan pertimbangan investasi yang terdokumentasi.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena realisasi dana untuk kebutuhan mendesak masih terhambat proses birokrasi dan belum didukung dana taktis TI yang fleksibel.",
        "rekomendasi": "1. Penyediaan dana taktis darurat TI untuk kebutuhan pemulihan layanan mendesak.\n2. Perencanaan anggaran stok perangkat kritis sejak awal tahun.\nKPI Target: penurunan waktu realisasi dana insidental TI.",
        "bukti": [
            "FIN1: Penganggaran layanan TI tervalidasi melalui Dokumen Anggaran TI.",
            "FIN2: Evaluasi investasi tervalidasi melalui dokumen analisis biaya-manfaat investasi keamanan cloud."
        ],
        "file_bukti": [
            {
                "label": "FIN1 - Dokumen Anggaran TI",
                "preview": "bukti_files/fin/fin1.png",
                "dokumen": [
                    "bukti_files/fin/FINANCIAL MANAGEMENT .pdf"
                ]
            },
            {
                "label": "FIN2 - Evaluasi Investasi TI",
                "preview": "bukti_files/fin/fin2.png",
                "dokumen": [
                    "bukti_files/fin/FINANCIAL MANAGEMENT .pdf"
                ]
            }
        ]
    },

    "Strategy Management": {
        "mean": 4.15,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Mengevaluasi keselarasan strategi TI dengan visi, misi, dan arah transformasi digital universitas.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa UPA-TIK telah memiliki dokumen strategi formal dan penyelarasan dengan arah strategis universitas.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena eksekusi strategi belum sepenuhnya dipantau melalui dashboard kinerja strategis dan masih terkendala kapasitas SDM.",
        "rekomendasi": "1. Sinkronisasi kapasitas SDM dengan target RSTI.\n2. Penerapan dashboard kinerja strategis untuk memantau capaian program.\nKPI Target: ketercapaian milestone kuartalan untuk program strategis RSTI.",
        "bukti": [
            "STR1: Pelibatan pimpinan tervalidasi melalui Notulen Rencana Strategis.",
            "STR2: Penyelarasan strategi tervalidasi melalui Dokumen Penyelarasan Strategi TI."
        ],
        "file_bukti": [
            {
                "label": "STR1 - Notulen Rencana Strategis",
                "preview": "bukti_files/str/str1.png",
                "dokumen": [
                    "bukti_files/str/NOTULEN RENCANA STRATEGIS.pdf"
                ]
            },
            {
                "label": "STR2 - Dokumen Penyelarasan Strategi TI",
                "preview": "bukti_files/str/str2.png",
                "dokumen": [
                    "bukti_files/str/DOKUMEN PENYELARASAN STRATEGI TI .pdf"
                ]
            }
        ]
    },

    "Supplier Management": {
        "mean": 4.03,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Menilai pengelolaan kontrak, koordinasi, evaluasi, dan pemantauan kinerja pemasok atau vendor eksternal.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa kerja sama dengan pemasok telah memiliki dokumen formal dan evaluasi tertulis.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena pemantauan SLA vendor masih dilakukan secara manual melalui komunikasi informal, belum melalui sistem tracking otomatis.",
        "rekomendasi": "1. Otomatisasi pemantauan SLA vendor melalui sistem ticketing.\n2. Penilaian vendor berbasis data log sistem, bukan hanya komunikasi manual.\nKPI Target: vendor SLA compliance rate terukur >95% per bulan.",
        "bukti": [
            "SUP1: Kerja sama pemasok tervalidasi melalui dokumen MOU resmi.",
            "SUP2: Evaluasi pemasok tervalidasi melalui Dokumen Evaluasi Berkala Kinerja Pemasok."
        ],
        "file_bukti": [
            {
                "label": "SUP1 - Dokumen MOU Vendor",
                "preview": "bukti_files/sup/sup1.png",
                "dokumen": [
                    "bukti_files/sup/MOU PT Indosat Tbk 2023 sampai 2028.pdf"
                ]
            },
            {
                "label": "SUP2 - Evaluasi Berkala Kinerja Pemasok",
                "preview": "bukti_files/sup/sup2.png",
                "dokumen": [
                    "bukti_files/sup/Dokumen_Evaluasi_Berkala_Kinerja_Pemasok_UNSRAT_Indosat.pdf"
                ]
            }
        ]
    },

    "Workforce & Talent Management": {
        "mean": 4.25,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Mengukur pengelolaan SDM TI, termasuk pelatihan, pengembangan kompetensi, pembagian tugas, dan evaluasi kinerja staf.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa pengembangan kompetensi staf telah berjalan melalui pelatihan dan dukungan institusi, tetapi evaluasi kinerja belum sepenuhnya berbasis metrik formal.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena belum terdapat sistem penilaian kinerja kuantitatif yang menghubungkan pelatihan, beban kerja, dan capaian layanan secara terukur.",
        "rekomendasi": "1. Penerapan sistem penilaian kinerja berbasis metrik.\n2. Pengukuran dampak pelatihan terhadap performa layanan.\n3. Pemantauan beban kerja teknisi melalui data tiket/proyek.\nKPI Target: 100% staf dievaluasi berdasarkan data penyelesaian tiket atau proyek.",
        "bukti": [
            "WF1: Program pelatihan dan pengembangan kompetensi staf tersedia.",
            "WF2: Evaluasi kebutuhan dan kinerja SDM belum didukung bukti dokumen formal berbasis metrik."
        ],
        "file_bukti": [
            {
                "label": "WF1 - Dokumentasi Pelatihan Staf TI",
                "preview": "bukti_files/wfm/wfm.png",
                "dokumen": [
                    "bukti_files/wfm/DOKUMENTASI PELATIHAN STAF IT.pdf"
                ]
            },
            {
                "label": "WF1 - Sertifikat Pelatihan Staf TI",
                "preview": "bukti_files/wfm/wfm.png",
                "dokumen": [
                    "bukti_files/wfm/SERTIFIKAT PELATHAN IT.pdf"
                ]
            }
        ]
    },

    "Incident Management": {
        "mean": 4.03,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Mengukur efektivitas pemulihan layanan ketika terjadi gangguan, termasuk pencatatan, pelacakan, komunikasi status, dan resolusi insiden.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa penanganan insiden telah memiliki SOP formal dan pembagian tanggung jawab yang jelas.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena pencatatan insiden belum sepenuhnya terpusat dan masih banyak bergantung pada komunikasi informal seperti telepon atau WhatsApp.",
        "rekomendasi": "1. Mewajibkan pencatatan insiden pada sistem resmi meskipun laporan awal masuk melalui WhatsApp atau telepon.\n2. Penyediaan buffer stock perangkat kritis untuk mempercepat pemulihan layanan.\n3. Pemantauan MTTR melalui sistem ticketing.\nKPI Target: penurunan Mean Time to Resolve (MTTR) pada insiden jaringan dan sistem.",
        "bukti": [
            "IM1: SOP penanganan insiden tersedia dan dipahami.",
            "IM2: Pencatatan dan pelacakan insiden terpusat belum memiliki bukti dokumen/log yang memadai.",
            "IM3: Komunikasi status insiden kepada pihak terkait tersedia melalui mekanisme komunikasi insiden."
        ],
        "file_bukti": [
            {
                "label": "IM1 - SOP Penanganan Insiden Layanan TI",
                "preview": "bukti_files/im/im1.png",
                "dokumen": [
                    "bukti_files/im/SOP_Penanganan_Insiden_Layanan_TI_UPT_TIK_UNSRAT.pdf"
                ]
            },
            {
                "label": "IM3 - Mekanisme Komunikasi Insiden",
                "preview": "bukti_files/im/im3.png",
                "dokumen": [
                    "bukti_files/im/Dokumen_Mekanisme_Komunikasi_Insiden_UPT_TIK_UNSRAT.pdf"
                ]
            }
        ]
    },

    "Service Desk": {
        "mean": 4.15,
        "maturity_level": 3,
        "gap_level": 1,
        "status_kesenjangan": "Butuh Perbaikan",
        "interpretasi": "Defined",
        "makna_variabel": "Menilai kejelasan saluran kontak, respons awal, dan efektivitas eskalasi sebagai titik kontak utama layanan TI.",
        "makna_level_aktual": "Level 3 (Defined) menunjukkan bahwa Service Desk telah memiliki panduan kontak, SOP layanan, dan prosedur eskalasi.",
        "makna_gap_aktual": "Gap Level 1 terjadi karena kanal resmi seperti E-Lapor belum digunakan secara optimal, sehingga pencatatan tiket dan pemantauan SLA masih terfragmentasi.",
        "rekomendasi": "1. Penegakan E-Lapor sebagai Single Point of Contact (SPOC) utama.\n2. Konfigurasi dashboard alert SLA untuk tiket yang melewati batas waktu.\n3. Pengurangan rekap manual menggunakan Excel atau Google Form.\nKPI Target: peningkatan First Contact Resolution (FCR) dan 100% tiket tercatat pada kanal resmi.",
        "bukti": [
            "SD1: Saluran kontak tervalidasi melalui Informasi Kontak Layanan dan Panduan Media Pengaduan.",
            "SD2: Respons awal tervalidasi melalui SOP Layanan Service Desk.",
            "SD3: Eskalasi layanan tervalidasi melalui Prosedur Eskalasi Service Desk."
        ],
        "file_bukti": [
            {
                "label": "SD1 - Informasi Kontak Layanan",
                "preview": "bukti_files/svd/svd1.png",
                "dokumen": [
                    "bukti_files/svd/INFORMASI KONTAK LAYANAN .pdf"
                ]
            },
            {
                "label": "SD2 - SOP Layanan Service Desk",
                "preview": "bukti_files/svd/svd2.png",
                "dokumen": [
                    "bukti_files/svd/SOP_Layanan_ServiceDesk_UPT_TIK_UNSRAT.pdf"
                ]
            },
            {
                "label": "SD3 - Prosedur Eskalasi Service Desk",
                "preview": "bukti_files/svd/svd3.png",
                "dokumen": [
                    "bukti_files/svd/Prosedur_Eskalasi_ServiceDesk_UPT_TIK_UNSRAT.pdf"
                ]
            }
        ]
    }
}