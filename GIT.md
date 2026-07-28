# Putting FINCH on GitHub

Your username: **panavkbysani2011-jpg**
Your repository: **finch-heatsink**

Everything on your computer is already committed and ready. You do not upload
files one by one. One command sends all 72 files at once.

---

# PART 1: Create the repository on GitHub

Checked just now, `github.com/panavkbysani2011-jpg/finch-heatsink` does not
exist yet. Create it first.

1. Go to **github.com** and sign in
2. Click the **+** at the top right, then **New repository**
3. Repository name, type exactly: `finch-heatsink`
4. Select **Public**
5. **Do not tick anything else.** No README, no .gitignore, no licence.
   The repository must be completely empty
6. Click **Create repository**

You will land on a page of setup instructions. Ignore all of it and come back
here.

---

# PART 2: Get a password token

GitHub will not accept your normal password from the command line. You need a
token, which acts as a one-off password.

1. Click your **profile picture**, top right
2. **Settings**
3. Scroll to the very bottom of the left sidebar, click **Developer settings**
4. **Personal access tokens**, then **Tokens (classic)**
5. **Generate new token**, then **Generate new token (classic)**
6. Fill in:
   - Note: `finch`
   - Expiration: `90 days`
   - Tick the box marked **repo** (this ticks several sub-boxes, that is correct)
7. Scroll down, click **Generate token**
8. **Copy the token now.** It looks like `ghp_aBcD1234...`
   It is shown only once. Paste it somewhere safe for the next five minutes

---

# PART 3: Upload everything

Open a terminal in your project folder, the one containing `finch`, `sim` and
`figures`. Run these three lines, one at a time:

```bash
git remote add origin https://github.com/panavkbysani2011-jpg/finch-heatsink.git
```

```bash
git branch -M main
```

```bash
git push -u origin main
```

The third line will ask for two things:

```
Username: panavkbysani2011-jpg
Password: <paste the ghp_... token, not your real password>
```

Nothing appears while you paste the token. That is normal, the characters are
hidden. Paste and press Enter.

You should see something ending with:

```
* [new branch]      main -> main
```

**Done.** All 72 files are now on GitHub. Refresh the repository page in your
browser to see them.

---

# PART 4: Turn on the website

1. In your repository, click **Settings** (top row of tabs)
2. Click **Pages** in the left sidebar
3. Under **Source**, choose **Deploy from a branch**
4. Branch: **main**. Folder: **/ (root)**
5. Click **Save**

Wait about two minutes. Your site appears at:

```
https://panavkbysani2011-jpg.github.io/finch-heatsink/
```

## Which page opens first

GitHub opens the file called `index.html`. In this project that is the
**tool**, not the overview.

**If that is fine,** share the overview using this link:

```
https://panavkbysani2011-jpg.github.io/finch-heatsink/finch/home.html
```

**If you want the overview to open first,** run this once in your project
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

On Windows without a Unix terminal, rename the two files by hand, then open
each HTML file in Notepad and use Find and Replace:

- First: replace `href="index.html"` with `href="tool.html"`
- Then: replace `href="home.html"` with `href="index.html"`

The order matters. Do the first replacement completely before starting the
second.

---

# PART 5: Saving changes later

Every time you change something, three lines:

```bash
git add -A
git commit -m "Say what you changed"
git push
```

That is the whole routine. The website updates itself about a minute after
each push.

Write messages that mean something. "Correct hub placement in the reference
geometry" is useful later. "Update" is not.

## Looking back at your history

```bash
git log --oneline     # list every change you have made
git diff              # what have I changed since the last save
git show HEAD         # show the most recent change in full
```

## Undoing something

```bash
git checkout HEAD~1 -- sim/physics2.py    # restore one file to how it was
git checkout main                          # go back to the latest version
```

Nothing you commit is ever lost. That is the point of doing this.

---

# If something goes wrong

### "remote origin already exists"

You ran the first command twice. Fix:

```bash
git remote remove origin
git remote add origin https://github.com/panavkbysani2011-jpg/finch-heatsink.git
```

### "failed to push some refs" or "Updates were rejected"

You ticked "Add a README" when creating the repository, so GitHub has a file
your computer does not know about. Fix:

```bash
git push -u origin main --force
```

Only ever use `--force` on your very first push to an empty repository.

### "Support for password authentication was removed"

You typed your real password. Use the `ghp_...` token from Part 2 instead.

### "Repository not found"

Either the repository has not been created yet, or the name is spelled
differently. Check that `github.com/panavkbysani2011-jpg/finch-heatsink` opens
in your browser before pushing.

### "src refspec main does not match any"

Nothing is committed. Check with `git log`. If it is empty:

```bash
git add -A
git commit -m "Initial commit"
git push -u origin main
```

### Website shows 404

Pages is not switched on yet, or you did not wait long enough. Recheck
Settings, Pages, and allow two minutes.

### Website loads but looks unstyled

`style.css` did not upload, or the name case is different. GitHub is case
sensitive, Windows is not.

---

# What is on your computer right now

```
72 files committed
2 commits
4.1 MB
0 uncommitted changes
```

Check any time with:

```bash
git status
```

"nothing to commit, working tree clean" means everything is safely saved.

## What is deliberately excluded

`.gitignore` keeps these out of the repository:

| Excluded | Why |
|---|---|
| `archive/old_screenshots/` | 14 MB of screenshots from earlier versions of the interface. Still on your computer, just not uploaded |
| `__pycache__/`, `*.pyc` | Python rebuilds these automatically |
| `.local/`, `.cache/` | System files, not part of the project |
| `.DS_Store`, `Thumbs.db` | Operating system clutter |

---

# For your report

> Interactive tool and technical report:
> https://panavkbysani2011-jpg.github.io/finch-heatsink/
>
> Source code and analysis scripts:
> https://github.com/panavkbysani2011-jpg/finch-heatsink
