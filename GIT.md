# Putting this on GitHub

The repository is already initialised and everything is committed. You do not
need to upload files individually. Three commands push the whole thing.

---

## What is already done

```
git init                 done
.gitignore written       done
71 files committed       done
```

Verify at any time:

```bash
git log --oneline
git status
```

`git status` reporting "nothing to commit, working tree clean" means every
file is safely tracked.

---

## Step 1. Create the remote repository

1. Sign in at [github.com](https://github.com)
2. Click **+** at the top right, then **New repository**
3. Repository name: `finch-heatsink`
4. Set **Public**. GitHub Pages requires this on free accounts
5. Leave **every** initialise option unticked. No README, no .gitignore, no
   licence. The repository must be empty or the first push will be rejected
6. Click **Create repository**

GitHub then shows a page of setup commands. Ignore them and use the ones below.

---

## Step 2. Connect and push

Run these three commands from the project folder, replacing `YOUR-USERNAME`:

```bash
git remote add origin https://github.com/YOUR-USERNAME/finch-heatsink.git
git branch -M main
git push -u origin main
```

That uploads all 71 files in a single operation.

### Authentication

GitHub no longer accepts account passwords from the command line. When
prompted for a password, supply a **personal access token**:

1. GitHub, top right avatar, **Settings**
2. Scroll to **Developer settings** at the bottom of the sidebar
3. **Personal access tokens**, then **Tokens (classic)**
4. **Generate new token (classic)**
5. Note: `finch upload`. Expiration: 90 days. Tick the **repo** scope
6. **Generate token**, then copy it immediately. It is shown once

Paste the token when prompted for a password. The username is your normal
GitHub username.

To avoid re-entering it:

```bash
git config --global credential.helper store
```

The token is then saved in plain text on first use, which is acceptable on a
personal machine.

---

## Step 3. Enable GitHub Pages

1. In the repository, click **Settings**
2. **Pages** in the left sidebar
3. Source: **Deploy from a branch**
4. Branch `main`, folder `/ (root)`, then **Save**

The site becomes available at:

```
https://YOUR-USERNAME.github.io/finch-heatsink/
```

First build takes one to two minutes.

### Important: the landing page

GitHub Pages serves `index.html` from the root. In this project `index.html`
is the tool and `home.html` is the overview, so the root URL currently opens
the tool.

Two options.

**Option A, leave it.** Share the direct link:

```
https://YOUR-USERNAME.github.io/finch-heatsink/finch/home.html
```

**Option B, rename so the overview is the landing page.** From the project
folder:

```bash
cd finch
mv index.html tool.html
mv home.html index.html
sed -i 's|href="index.html"|href="tool.html"|g; s|href="home.html"|href="index.html"|g' *.html
cd ..
cp finch/*.html finch/style.css .
git add -A
git commit -m "Serve overview page at repository root"
git push
```

The `cp` places copies at the root so Pages finds them, while the originals
stay in `finch/` for local use.

On Windows without a Unix shell, rename the two files manually, then use find
and replace in a text editor. Replace `href="index.html"` with
`href="tool.html"` first, then `href="home.html"` with `href="index.html"`.
Order matters.

---

## Working with version control from now on

### After making changes

```bash
git add -A
git commit -m "Describe what changed"
git push
```

Write commit messages that describe the change, not the file. "Correct hub
placement in the reference geometry" is useful. "Update files" is not.

### Reviewing history

```bash
git log --oneline              # every commit, one line each
git log --stat                 # with the files each touched
git show HEAD                  # the most recent change in full
git diff                       # uncommitted changes
```

### Recovering earlier work

```bash
git checkout HEAD~1 -- sim/physics2.py    # one file from the previous commit
git checkout 232fdcd                       # inspect an old commit
git checkout main                          # return to the current state
```

Nothing committed is ever lost, which is the reason for doing this.

### Working on something risky

```bash
git checkout -b experiment
# make changes freely
git checkout main          # abandon them
git merge experiment       # or keep them
```

---

## What is deliberately not tracked

`.gitignore` excludes:

| Excluded | Reason |
|---|---|
| `archive/old_screenshots/` | 14 MB of interface captures from earlier design iterations. Superseded, kept locally only |
| `__pycache__/`, `*.pyc` | Regenerated automatically |
| `.local/`, `.cache/`, shell files | Sandbox artefacts, not part of the project |
| `.DS_Store`, `Thumbs.db` | Operating system clutter |

The repository is 4.1 MB, comfortably inside GitHub's limits.

---

## If something goes wrong

**"remote origin already exists"**

```bash
git remote remove origin
git remote add origin https://github.com/YOUR-USERNAME/finch-heatsink.git
```

**"failed to push some refs" or "rejected, fetch first"**

The remote repository was created with a README. Either delete it and start
again with an empty one, or force the first push:

```bash
git push -u origin main --force
```

Only use `--force` on the very first push to an otherwise empty repository.

**"Support for password authentication was removed"**

You entered your account password. Use a personal access token instead, as
described in Step 2.

**"src refspec main does not match any"**

Nothing has been committed yet. Run `git log` to check. If empty:

```bash
git add -A
git commit -m "Initial commit"
```

**Pages shows 404**

Pages was not enabled, or the branch is wrong. Recheck Settings, Pages. Allow
two minutes after the first commit.

**Site loads without styling**

`style.css` was not uploaded, or filename case does not match. GitHub Pages is
case sensitive; Windows is not.

---

## Citing it

> Interactive tool and technical report:
> https://YOUR-USERNAME.github.io/finch-heatsink/
>
> Source code and analysis scripts:
> https://github.com/YOUR-USERNAME/finch-heatsink
