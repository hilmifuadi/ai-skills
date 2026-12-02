# ai-skills

Kumpulan Agent Skill buatan sendiri, siap dipakai di Claude (claude.ai, Claude Code) atau agent lain yang mendukung format `SKILL.md`.

## Daftar Skill

| Skill | Fungsi |
|---|---|
| [`compare-pc`](./compare-pc/SKILL.md) | Membandingkan atau menilai PC rakitan/laptop (bekas/baru) dengan skor 0–100: Local LLM, game AAA, render 4K, multitasking, upgradability, value per rupiah, biaya listrik, dan checklist cek barang bekas. Fokus pasar Indonesia. |

## Cara Pakai

**Claude.ai** — download folder skill, zip, lalu upload lewat menu Skills di pengaturan Claude.

**Claude Code** — salin folder skill ke `~/.claude/skills/` (global) atau `.claude/skills/` (per project):

```bash
git clone https://github.com/hilmifuadi/ai-skills.git
cp -r ai-skills/compare-pc ~/.claude/skills/
```

Lalu panggil dengan `@compare-pc` atau cukup minta Claude membandingkan spesifikasi PC/laptop.

**Praktis** - cukup minta agent untuk "Pasang skill dari https://github.com/hilmifuadi/ai-skills"
## Lisensi

[MIT](./LICENSE)
