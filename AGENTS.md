# Instructions for agents

Read all `README.md` files first, including those in the subfolders. They explain the structure and conventions of this repository.

- Never change, rename or delete files in `input/` or in the datasets listed in `config.toml`.
- Put new scripts in the root folder and number them in order of execution, e.g. `_10_list_papers.py`. Do not create a `code/` folder or a `utils.py`.
- Put paths and parameters in `config.toml`, not in the scripts.
- Write numbers for the manuscript with `write_stats()` (see `README.md`).
- Never print or copy the contents of `.env`.

Keep personal preferences out of this file. They belong in files that `.gitignore` excludes, such as `CLAUDE.local.md`, or in your home directory.
