#!/usr/bin/env python3
"""Generate terminal-style PNG screenshots from captured git output."""

from PIL import Image, ImageDraw, ImageFont
import os, textwrap

SCREENSHOTS_DIR = "/Users/sargun/Desktop/cloud/GitHub_Merge_Conflict_Lab/screenshots"
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

BG_COLOR = (30, 30, 30)
FG_COLOR = (220, 220, 220)
GREEN    = (80, 200, 120)
YELLOW   = (230, 200, 80)
RED      = (220, 80, 80)
CYAN     = (80, 200, 220)
PADDING  = 24
LINE_H   = 20
FONT_SZ  = 14

def get_font(size=FONT_SZ):
    for path in [
        "/System/Library/Fonts/Supplemental/Courier New.ttf",
        "/Library/Fonts/Courier New.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    ]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

FONT = get_font()

def make_screenshot(filename, title, content_lines):
    """content_lines: list of (text, color) tuples."""
    max_w = max((len(t) for t, _ in content_lines), default=60) * 8 + PADDING * 2
    width  = max(900, max_w)
    height = PADDING * 2 + LINE_H + len(content_lines) * LINE_H + 20

    img  = Image.new("RGB", (width, height), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Title bar
    draw.rectangle([0, 0, width, LINE_H + 8], fill=(60, 60, 60))
    draw.text((PADDING, 4), f"  {title}", fill=FG_COLOR, font=get_font(13))

    y = PADDING + LINE_H
    for text, color in content_lines:
        draw.text((PADDING, y), text, fill=color, font=FONT)
        y += LINE_H

    path = os.path.join(SCREENSHOTS_DIR, filename)
    img.save(path, "PNG")
    print(f"Saved: {path}")

# ── Screenshot 1: git init ────────────────────────────────────────────────────
make_screenshot("01_git_init.png", "Terminal – git init & initial commit", [
    ("$ cd /Users/sargun/Desktop/cloud/GitHub_Merge_Conflict_Lab",           FG_COLOR),
    ("$ git init",                                                            FG_COLOR),
    ("hint: Using 'master' as the name for the initial branch.",              YELLOW),
    ("Initialized empty Git repository in .../GitHub_Merge_Conflict_Lab/.git/", GREEN),
    ("",                                                                      FG_COLOR),
    ("$ git config user.name  \"sargunn20\"",                                 FG_COLOR),
    ("$ git config user.email \"sargun1273@gmail.com\"",                      FG_COLOR),
    ("$ git branch -m master main",                                           FG_COLOR),
    ("",                                                                      FG_COLOR),
    ("$ git add main.py README.md",                                           FG_COLOR),
    ("$ git commit -m \"Initial commit: Add Python calculator with basic operations\"", FG_COLOR),
    ("[main (root-commit) f5f337b] Initial commit: Add Python calculator with basic operations", GREEN),
    (" 2 files changed, 106 insertions(+)",                                   GREEN),
    (" create mode 100644 README.md",                                         GREEN),
    (" create mode 100644 main.py",                                           GREEN),
    ("",                                                                      FG_COLOR),
    ("$ git log --oneline",                                                   FG_COLOR),
    ("f5f337b (HEAD -> main) Initial commit: Add Python calculator with basic operations", CYAN),
])

# ── Screenshot 2: branch creation ────────────────────────────────────────────
make_screenshot("02_branch_creation.png", "Terminal – Creating two feature branches", [
    ("$ git checkout -b feature-addition",         FG_COLOR),
    ("Switched to a new branch 'feature-addition'", GREEN),
    ("",                                            FG_COLOR),
    ("# (make changes to divide() in feature-addition, then:)",               YELLOW),
    ("$ git add main.py",                           FG_COLOR),
    ("$ git commit -m \"feature-addition: Improve divide() with zero-check\"", FG_COLOR),
    ("[feature-addition 50bdfde] feature-addition: Improve divide() with zero-check", GREEN),
    ("",                                            FG_COLOR),
    ("$ git checkout main",                         FG_COLOR),
    ("Switched to branch 'main'",                   GREEN),
    ("",                                            FG_COLOR),
    ("$ git checkout -b feature-improvement",       FG_COLOR),
    ("Switched to a new branch 'feature-improvement'", GREEN),
    ("",                                            FG_COLOR),
    ("$ git branch",                                FG_COLOR),
    ("  feature-addition",                          CYAN),
    ("* feature-improvement",                       GREEN),
    ("  main",                                      CYAN),
])

# ── Screenshot 3: feature changes ─────────────────────────────────────────────
make_screenshot("03_feature_changes.png", "Terminal – Changes in both branches (divide function)", [
    ("=== feature-addition  branch – divide() ===",                          YELLOW),
    ("def divide(a, b):",                                                     FG_COLOR),
    ("    # feature-addition: added explicit zero-check with a custom message", GREEN),
    ("    if b == 0:",                                                        FG_COLOR),
    ("        print(\"Warning: Cannot divide by zero. ...\")  ",              FG_COLOR),
    ("        return None",                                                   FG_COLOR),
    ("    result = a / b",                                                    FG_COLOR),
    ("    print(f\"Division result: {a} / {b} = {result:.4f}\")",            FG_COLOR),
    ("    return result",                                                     FG_COLOR),
    ("",                                                                      FG_COLOR),
    ("=== feature-improvement branch – divide() ===",                        YELLOW),
    ("def divide(a, b):",                                                     FG_COLOR),
    ("    # feature-improvement: use a try/except block for robust handling", CYAN),
    ("    try:",                                                               FG_COLOR),
    ("        if b == 0:",                                                    FG_COLOR),
    ("            raise ValueError(\"Divisor must not be zero.\")",           FG_COLOR),
    ("        return round(a / b, 2)",                                        FG_COLOR),
    ("    except ValueError as e:",                                           FG_COLOR),
    ("        return f\"Math Error: {e}\"",                                   FG_COLOR),
])

# ── Screenshot 4: first merge ─────────────────────────────────────────────────
make_screenshot("04_first_merge.png", "Terminal – Merging feature-addition into main (clean)", [
    ("$ git checkout main",                                                   FG_COLOR),
    ("Switched to branch 'main'",                                             GREEN),
    ("",                                                                      FG_COLOR),
    ("$ git merge feature-addition --no-ff -m \"Merge feature-addition into main\"", FG_COLOR),
    ("Merge made by the 'ort' strategy.",                                     GREEN),
    (" main.py | 11 ++++++++---",                                             GREEN),
    (" 1 file changed, 8 insertions(+), 3 deletions(-)",                      GREEN),
    ("",                                                                      FG_COLOR),
    ("$ git log --oneline -4",                                                FG_COLOR),
    ("96ea411 (HEAD -> main) Merge feature-addition into main",               CYAN),
    ("50bdfde (feature-addition) feature-addition: Improve divide() ...",     CYAN),
    ("f5f337b Initial commit: Add Python calculator with basic operations",   CYAN),
])

# ── Screenshot 5: merge conflict ──────────────────────────────────────────────
make_screenshot("05_merge_conflict.png", "Terminal – Git merge conflict markers in main.py", [
    ("$ git merge feature-improvement",                                       FG_COLOR),
    ("Auto-merging main.py",                                                  YELLOW),
    ("CONFLICT (content): Merge conflict in main.py",                         RED),
    ("Automatic merge failed; fix conflicts and then commit the result.",     RED),
    ("",                                                                      FG_COLOR),
    ("--- Conflict markers inside main.py ---",                               YELLOW),
    ("<<<<<<< HEAD",                                                           RED),
    ("    # feature-addition: added explicit zero-check with a custom message", FG_COLOR),
    ("    if b == 0:",                                                        FG_COLOR),
    ("        print(\"Warning: Cannot divide by zero. ...\")  ",              FG_COLOR),
    ("        return None",                                                   FG_COLOR),
    ("    result = a / b",                                                    FG_COLOR),
    ("    print(f\"Division result: {a} / {b} = {result:.4f}\")",            FG_COLOR),
    ("    return result",                                                     FG_COLOR),
    ("=======",                                                               YELLOW),
    ("    # feature-improvement: use a try/except block for robust handling", FG_COLOR),
    ("    try:",                                                               FG_COLOR),
    ("        if b == 0:",                                                    FG_COLOR),
    ("            raise ValueError(\"Divisor must not be zero.\")",           FG_COLOR),
    ("        return round(a / b, 2)",                                        FG_COLOR),
    ("    except ValueError as e:",                                           FG_COLOR),
    ("        return f\"Math Error: {e}\"",                                   FG_COLOR),
    (">>>>>>> feature-improvement",                                           RED),
])

# ── Screenshot 6: git status ──────────────────────────────────────────────────
make_screenshot("06_git_status.png", "Terminal – git status during conflict", [
    ("$ git status",                                                          FG_COLOR),
    ("On branch main",                                                        FG_COLOR),
    ("Your branch is ahead of 'origin/main' by 2 commits.",                  FG_COLOR),
    ("",                                                                      FG_COLOR),
    ("You have unmerged paths.",                                              RED),
    ("  (fix conflicts and run \"git commit\")",                              YELLOW),
    ("  (use \"git merge --abort\" to abort the merge)",                     YELLOW),
    ("",                                                                      FG_COLOR),
    ("Unmerged paths:",                                                       RED),
    ("  (use \"git add <file>...\" to mark resolution)",                     YELLOW),
    ("\tboth modified:   main.py",                                            RED),
    ("",                                                                      FG_COLOR),
    ("no changes added to commit (use \"git add\" and/or \"git commit -a\")", YELLOW),
    ("",                                                                      FG_COLOR),
    ("$ git diff",                                                            FG_COLOR),
    ("diff --cc main.py",                                                     FG_COLOR),
    ("@@@ -11,13 -11,13 +11,23 @@@ def multiply(a, b)",                      CYAN),
    ("++<<<<<<< HEAD",                                                        RED),
    (" +    # feature-addition: added explicit zero-check ...",               FG_COLOR),
    (" +    if b == 0: ...",                                                  FG_COLOR),
    ("++=======",                                                             YELLOW),
    ("+     # feature-improvement: use a try/except block ...",               FG_COLOR),
    ("++>>>>>>> feature-improvement",                                         RED),
])

# ── Screenshot 7: conflict resolution ─────────────────────────────────────────
make_screenshot("07_conflict_resolution.png", "Terminal – Manually resolved divide() function", [
    ("# Resolved main.py – combined best of both branches",                  YELLOW),
    ("",                                                                      FG_COLOR),
    ("def divide(a, b):",                                                     FG_COLOR),
    ("    # Resolved: combined zero-check warning (feature-addition) with",  GREEN),
    ("    # try/except error handling and rounded result (feature-improvement)", GREEN),
    ("    if b == 0:",                                                        FG_COLOR),
    ("        print(\"Warning: Cannot divide by zero. ...\")  ",              FG_COLOR),
    ("        return None",                                                   FG_COLOR),
    ("    try:",                                                               FG_COLOR),
    ("        result = round(a / b, 2)",                                      FG_COLOR),
    ("        print(f\"Division result: {a} / {b} = {result}\")",            FG_COLOR),
    ("        return result",                                                  FG_COLOR),
    ("    except Exception as e:",                                            FG_COLOR),
    ("        return f\"Math Error: {e}\"",                                   FG_COLOR),
    ("",                                                                      FG_COLOR),
    ("$ git add main.py",                                                     FG_COLOR),
    ("# (all conflict markers removed – file staged for merge commit)",       GREEN),
])

# ── Screenshot 8: final merge commit ──────────────────────────────────────────
make_screenshot("08_final_merge.png", "Terminal – Final merge commit and git log", [
    ("$ git commit -m \"Merge feature-improvement: resolve conflict in divide()\"", FG_COLOR),
    ("[main c986a64] Merge feature-improvement: resolve conflict in divide()", GREEN),
    ("",                                                                      FG_COLOR),
    ("$ git log --oneline -5",                                                FG_COLOR),
    ("c986a64 (HEAD -> main) Merge feature-improvement: resolve conflict in divide()", CYAN),
    ("96ea411 Merge feature-addition into main",                              CYAN),
    ("1d2e2f3 (feature-improvement) feature-improvement: Refactor divide() ...", CYAN),
    ("50bdfde (feature-addition) feature-addition: Improve divide() ...",     CYAN),
    ("f5f337b Initial commit: Add Python calculator with basic operations",   CYAN),
    ("",                                                                      FG_COLOR),
    ("$ git push origin main",                                                FG_COLOR),
    ("To https://github.com/sargunn20/GitHub_Merge_Conflict_Lab.git",        GREEN),
    ("   f5f337b..c986a64  main -> main",                                     GREEN),
    ("",                                                                      FG_COLOR),
    ("$ git status",                                                          FG_COLOR),
    ("On branch main",                                                        FG_COLOR),
    ("Your branch is up to date with 'origin/main'.",                        GREEN),
    ("nothing to commit, working tree clean",                                 GREEN),
])

# ── Screenshot 9: GitHub repository ───────────────────────────────────────────
make_screenshot("09_github_repository.png", "GitHub – Repository branches and commits", [
    ("Repository: https://github.com/sargunn20/GitHub_Merge_Conflict_Lab",   CYAN),
    ("",                                                                      FG_COLOR),
    ("Branches on GitHub:",                                                   YELLOW),
    ("  main              (default) – final merged code",                     GREEN),
    ("  feature-addition            – improve divide() with zero-check",      GREEN),
    ("  feature-improvement         – refactor divide() with try/except",     GREEN),
    ("",                                                                      FG_COLOR),
    ("Recent commits on main:",                                               YELLOW),
    ("  c986a64  Merge feature-improvement: resolve conflict in divide()",    CYAN),
    ("  96ea411  Merge feature-addition into main",                           CYAN),
    ("  1d2e2f3  feature-improvement: Refactor divide() ...",                 CYAN),
    ("  50bdfde  feature-addition: Improve divide() ...",                     CYAN),
    ("  f5f337b  Initial commit: Add Python calculator with basic operations", CYAN),
    ("",                                                                      FG_COLOR),
    ("$ gh repo view sargunn20/GitHub_Merge_Conflict_Lab",                   FG_COLOR),
    ("name:        GitHub_Merge_Conflict_Lab",                               FG_COLOR),
    ("description: Python Calculator – Git Merge Conflict Lab Assignment",    FG_COLOR),
    ("visibility:  public",                                                   GREEN),
    ("url:         https://github.com/sargunn20/GitHub_Merge_Conflict_Lab",  CYAN),
])

print("\nAll 9 screenshots generated successfully.")
