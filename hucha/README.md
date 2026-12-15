# Staged exercises

Sixty self-checking scripts for the `ut01`, `ut02` and `ut03` extension
folders, ready to commit one by one. This folder lives only on this branch
and never goes to `main`.

## Apply

```bash
git fetch origin main hucha-jueves
git switch -c exercises-batch-thursday origin/main
git restore --source=origin/hucha-jueves --worktree -- hucha
bash hucha/aplicar.sh
rm -rf hucha
python .github/scripts/run_exercises.py
```

Then push the branch, open a pull request, wait for green CI and merge.
