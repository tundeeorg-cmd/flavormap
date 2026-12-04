.PHONY: release-dry freeze parse-state load-state dedup-state acquisition-sheet acquisition paper-audit paper labels-body lexicon-groups lexicon-apply rq1 setup db-up db-down db-reset db-dump parquet scrape scrape-dcp scrape-kapook ingest cook-along lexicon lexicon-coverage interviews backup dcp-manual parse-mthai load-mthai labels status status-snapshot clean analyze vision figures api web export test all verify

setup: db-up
	uv sync
	uv run playwright install
	uv run python -m scripts.migrate

db-up:
	docker compose up -d --wait

db-down:
	docker compose down

# DESTROYS THE LIVE DATABASE VOLUME, and every row in it. Not needed for restores
# (scripts/restore_db.sh --force replaces a database safely) or for verification
# (make verify uses a throwaway stack). Take `make db-dump` first if you run this.
db-reset:
	docker compose down -v
	docker compose up -d --wait
	uv run python -m scripts.migrate

# HD-31: encrypted off-laptop backup of the interview files and the newest dump.
#   make backup TO=/Volumes/YourDrive
# Refuses a destination on the laptop's own disk; gpg asks for the passphrase.
backup:
	@test -n "$(TO)" || (echo "Usage: make backup TO=/path/to/external/drive" >&2; exit 1)
	./scripts/backup.sh "$(TO)"

# Timestamped, gzip-compressed pg_dump to data/exports/ (gitignored) — scripts/dump_db.sh.
# Carries the full parsed corpus, so it never leaves the machine it was taken on.
db-dump:
	./scripts/dump_db.sh

# Fetch only, per source — writes to data/raw/{source}/ (gitignored), touches no
# database. Both are resumable: neither fetcher re-requests a file already on disk, so
# re-running after a partial run only requests what is still missing.
scrape-dcp:
	uv run python -m scripts.fetch_dcp_food

scrape-kapook:
	uv run python -m scripts.fetch_kapook

scrape: scrape-dcp scrape-kapook

# Fetch, then parse-and-load both sources. `ingest` depends on `scrape` so `make ingest`
# alone takes a fresh clone all the way to a loaded `recipes` table; `make scrape` (or a
# single `scrape-*` target) on its own still works for re-fetching without touching the
# database.
#
# kapook_cooking loads under HD-22 option C only (docs/decisions.md, decided
# 2026-09-12): a page becomes a `recipes` row only when it carries exactly one
# ingredient section — the unambiguous case. Multi-section pages (roundups, or one dish
# split across sections) still get a raw_recipes row, just no recipes row, pending the
# rest of HD-22.
ingest: scrape
	uv run python -m scripts.parse_dcp
	uv run python -m scripts.parse_kapook

# HD-6/HD-10 — the hand-authored lexicon (data/reference/lexicon/*.csv) into
# canonical_ingredients, ingredient_aliases, ingredient_alias_splits and
# ingredient_conflations (all-or-nothing; nothing is ever deleted), then
# recipe_ingredients rebuilt from it, then the per-source coverage report. Run after
# every authoring batch.
lexicon:
	uv run python -m scripts.load_lexicon
	uv run python -m scripts.canonicalise
	uv run python -m scripts.acquisition
	uv run python -m scripts.lexicon_coverage

# HD-6 authoring loop: (1) make lexicon-groups writes the grouped worksheet
# (data/interim/lexicon_groups.csv, suggestions only); (2) add entries to
# canonical_ingredients.csv and fill decision / group_decision in the worksheet;
# (3) make lexicon-apply shows what would be added, make lexicon-apply WRITE=1 appends it;
# (4) make lexicon.
lexicon-groups:
	uv run python -m scripts.lexicon_groups

lexicon-apply:
	uv run python -m scripts.lexicon_apply $(if $(WRITE),--write,)

# Mention coverage only (T1.17); `make lexicon` already runs it after each load.
lexicon-coverage:
	uv run python -m scripts.lexicon_coverage

# HD-35 — hand-transcribed DCP forms (data/dcp_manual/*.toml, gitignored) for documents
# with no text layer. Flagged extraction_method='manual'. All-or-nothing.
dcp-manual:
	uv run python -m scripts.load_dcp_manual

# mthai_food: report only (counts, fill rates, duplicates against Kapook), or load
# (HD-40 decided 2026-11-06: Kapook + MThai; single-section posts only, per HD-22).
parse-mthai:
	uv run python -m scripts.parse_mthai

load-mthai:
	uv run python -m scripts.parse_mthai --load

# T1.15 / HD-37: write the title/category labels (rules 1-2, high) for the commercial
# register into province_attribution. Body-text labels wait for the hand reading.
labels:
	uv run python -m scripts.apply_labels

# HD-37 rule 3: region labels from body text read by hand (data/interim/hd37d_body_text_reading.csv).
# Run after `make labels`; title/category labels win.
labels-body:
	uv run python -m scripts.apply_body_text_labels

# HD-29/HD-30 — fieldwork interview files (data/interviews/*.toml, gitignored) into
# informants, interview_dishes and the domestic register. All-or-nothing; refuses any
# file without consent or with personal data.
interviews:
	uv run python -m scripts.load_interviews

# RQ4 — hand-written cook-along logs (data/cook_along/*.toml) into cook_along_log.
# All-or-nothing: one invalid file, including one carrying personal data, loads none.
cook-along:
	uv run python -m scripts.load_cook_along

clean:
	@echo "make clean: not yet implemented" && exit 1

# §7.5 — eligible-province counts at every threshold 5-30, per register, from
# v_recipes_clean. Writes data/processed/eligibility_sweep.csv. The only analysis step
# built so far; the rest of `analyze` does not exist yet.
analyze:
	uv run python -m scripts.eligibility_sweep

# RQ1 (DH2027): official↔commercial distance per region, TF-IDF primary, prevalence
# sensitivity, permutation p-values and bootstrap CIs, pooled and per commercial source;
# then Figure 6. Needs the lexicon (make lexicon) and fresh Parquet.
# REVIEWED=1: researcher-drafted or reviewed entries only (writes *_reviewed files).
# HD-15 / T1.12: ranked ที่มา coding file (gitignored, merge-safe), then load + coverage.
acquisition-sheet:
	uv run python -m scripts.acquisition --generate

acquisition:
	uv run python -m scripts.acquisition

# HD-39: state-promotional register (TAT now; m-culture's ingredient rows await MC_SPLIT).
parse-state:
	uv run python -m scripts.parse_state_promo

load-state:
	uv run python -m scripts.parse_state_promo --load

dedup-state:
	uv run python -m scripts.parse_state_promo --dedup

# T2.10 data freeze (Sun 13 Dec): dry run by default; EXECUTE=1 refused before the date.
freeze:
	uv run python -m scripts.freeze $(if $(EXECUTE),--execute,)

# T3.6/T3.7 release builders, dry run only: data/release/ (gitignored), nothing published.
release-dry:
	uv run python -m src.release

paper-audit:
	uv run python -m scripts.paper_audit $(if $(DRAFT),--draft $(DRAFT),) $(if $(WRITE),--write,)

# DH2027 PDF from paper/dh2027/draft.md, Thai set in the bundled Sarabun (OFL). SUBMISSION=1
# drops the draft banner and writes DH2027_submission.pdf instead of DH2027_draft_v2.pdf.
paper:
	uv run python paper/dh2027/build_pdf.py $(if $(SUBMISSION),--submission,)

rq1: parquet
	uv run python -m scripts.run_rq1 $(if $(REVIEWED),--reviewed-only,)
	uv run python -m scripts.make_figure6 $(if $(REVIEWED),--reviewed-only,)

vision:
	@echo "make vision: not yet implemented" && exit 1

# Rule 5 — every figure is regenerated from the database, never hand-edited. Figures not
# listed here do not exist yet; a figure that stops regenerating is a broken build, not a
# stale file to be patched.
figures:
	uv run python -m scripts.make_figure2
	uv run python -m scripts.make_figure4
	uv run python -m scripts.make_fidelity_matrix
	uv run python -m scripts.make_figure6

api:
	uv run uvicorn src.api.main:app --reload --port 8000

web:
	@echo "make web: not yet implemented" && exit 1

# Analysis inputs as Parquet (T1.18): data/processed/*.parquet, gitignored, PDPA-scanned
# before anything is written. Not the public release, which is `export` (HD-20).
parquet:
	uv run python -m scripts.export_parquet

export:
	@echo "make export: not yet implemented" && exit 1

# Read-only snapshot of where the project stands. Never writes to the database.
status:
	uv run python -m scripts.status

# The same snapshot, aggregate counts only (HD-28), written to
# data/coverage/status_YYYY-MM-DD.md for committing, so progress shows in git history.
status-snapshot:
	uv run python -m scripts.status --snapshot

test:
	uv run pytest
	uv run ruff check .
	uv run mypy

all: clean analyze figures

# Fresh-clone reproducibility check (CLAUDE.md §2.2): applies every migration to an
# empty database and runs the full test suite against it. Runs on a THROWAWAY stack
# (project flavormap_verify, port $${VERIFY_PORT:-5439}) via scripts/verify.sh, and never
# touches the live database. It used to be `db-reset test`, which deleted the live volume.
verify:
	./scripts/verify.sh
