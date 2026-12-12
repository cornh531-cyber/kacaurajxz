# Integrasi agent
Instruksi ini portable, bukan plugin resmi atau jaminan kompatibilitas versi. Letakkan folder skill di workspace lalu minta agent membaca `SKILL.md`; beri akses Blender dan file proyek secara eksplisit. Hak akses dan persetujuan tetap mengikuti platform.

| Agent | Cara umum |
|---|---|
| Claude / Claude Code | Tambahkan skill ke proyek; arahkan melalui instruksi proyek atau `CLAUDE.md` untuk membaca `SKILL.md`. |
| Codex / OpenAI agents | Tambahkan instruksi pada `AGENTS.md` di root proyek untuk membaca `SKILL.md`. |
| OpenCode | Arahkan instruksi proyek `AGENTS.md` ke `SKILL.md`; verifikasi dokumentasi versi yang dipakai. |
| Gemini CLI | Arahkan `GEMINI.md` ke `SKILL.md`. |
| OpenClaw / Hermes Agent | Berikan path `SKILL.md` dalam instruksi agent, atau impor dengan mekanisme skill versi instalasi Anda. |
| Arena Agent dan agent lain | Minta agent membuka file `SKILL.md` di workspace dan mematuhi workflow-nya; tool shell dan Blender harus tersedia untuk render. |

Contoh isi file instruksi proyek: `Sebelum tugas animasi 3D, baca kacaurajxz-skill/SKILL.md dan ikuti gerbang persetujuan serta auditnya.` Jangan menimpa konfigurasi pengguna tanpa izin.
