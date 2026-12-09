 cat data/sample/instruments.json
{
  "instrument": {
    "ticker": "AAPL",
    "name": "Apple Inc.",
    "currency": "USD",
    "market": "NASDAQ"
  },
  "benchmark": {
    "ticker": "SP500",
    "name": "S&P 500",
    "currency": "USD",
    "market": "US"
  }
}
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (gaspard-le_cam) $ head data/sample/prices.csv
date,ticker,open,high,low,close,volume
2026-09-01,AAPL,249.20,251.50,248.00,250.00,38000000
2026-09-01,SP500,6592.00,6615.00,6580.00,6600.00,0
2026-09-02,AAPL,250.80,252.80,249.60,251.30,39500000
2026-09-02,SP500,6607.00,6627.00,6595.00,6612.00,0
2026-09-03,AAPL,249.60,251.30,248.40,249.80,41000000
2026-09-03,SP500,6596.00,6613.00,6584.00,6598.00,0
2026-09-04,AAPL,251.30,253.60,250.10,252.10,42500000
2026-09-04,SP500,6612.00,6635.00,6600.00,6620.00,0
2026-09-08,AAPL,251.90,253.90,250.70,252.40,44000000









 $ git branch
*gaspard-le_cam 
  main
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (gaspard-le_cam ) $ git add /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam 
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (gaspard-le_cam ) $ git commit -m "ajout fichiergaspard-le_cam "
[gaspard-le_cam  a89b413] ajout fichiergaspard-le_cam 
 2 files changed, 43 insertions(+)
 create mode 100644 evidence/gaspard-le_cam /td_03_linux_basics.sh
 create mode 100644 evidence/gaspard-le_cam /test_branch_gaspard-le_cam .txt
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (gaspard-le_cam ) $ git push
Enumerating objects: 7, done.
Counting objects: 100% (7/7), done.
Delta compression using up to 2 threads
Compressing objects: 100% (5/5), done.
Writing objects: 100% (5/5), 919 bytes | 919.00 KiB/s, done.
Total 5 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (1/1), completed with 1 local object.
To https://github.com/Gaspou22300/esilv-marketpulse-g05-t06
   0364382..a89b413 gaspard-le_cam  ->gaspard-le_cam 
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (gaspard-le_cam ) $ cd evidence/gaspard-le_cam 
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (gaspard-le_cam ) $ ls -la
total 16
drwxrwxrwx+ 2 codespace codespace 4096 Oct 16 14:07 .
drwxrwxrwx+ 3 codespace root      4096 Oct 16 14:07 ..
-rw-rw-rw-  1 codespace codespace  868 Oct 16 14:14 td_03_linux_basics.sh
-rw-rw-rw-  1 codespace codespace  273 Oct 14 14:33 test_branch_gaspard-le_cam .txt
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (gaspard-le_cam ) $ cp test_branch_gaspard-le_cam .txt td_02_git_and_github_basics.txt
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (gaspard-le_cam ) $ rm test_branch_gaspard-le_cam .txt





















@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (gaspard-le_cam ) $ git branch -dgaspard-le_cam 
warning: not deleting branch 'gaspard-le_cam ' that is not yet merged to
         'refs/remotes/origin/gaspard-le_cam ', even though it is merged to HEAD
error: the branch 'gaspard-le_cam ' is not fully merged
hint: If you are sure you want to delete it, run 'git branch -Dgaspard-le_cam '
hint: Disable this message with "git config set advice.forceDeleteBranch false"
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (gaspard-le_cam ) $ git branch -Dgaspard-le_cam 
Deleted branchgaspard-le_cam  (was 71320e3).
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (gaspard-le_cam ) $ git branch
*gaspard-le_cam 
  main
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (dan
iel_morabi) $ git mergegaspard-le_cam 
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (gaspard-le_cam ) $ git branch
*gaspard-le_cam 
  main
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (gaspard-le_cam ) $ git branch main
fatal: a branch named 'main' already exists
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (gaspard-le_cam ) $ git checkout main
D       TEAM_TEMPLATE.md
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (main) $ git mergegaspard-le_cam 
Updating 4cc1356..71320e3
Fast-forward
 evidence/gaspard-le_cam /td_02_git_and_github_basics.txt | 17 +++++++++++++++++
 evidence/gaspard-le_cam /td_03_linux_basics.sh           | 63 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 evidence/test_branch_gaspard-le_cam .txt                 | 17 +++++++++++++++++
 3 files changed, 97 insertions(+)
 create mode 100644 evidence/gaspard-le_cam /td_02_git_and_github_basics.txt
 create mode 100644 evidence/gaspard-le_cam /td_03_linux_basics.sh
 create mode 100644 evidence/test_branch_gaspard-le_cam .txt
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (main) $ git status
On branch main
Your branch is ahead of 'origin/main' by 3 commits.
  (use "git push" to publish your local commits)

Changes not staged for commit:
  (use "git add/rm <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        deleted:    ../../TEAM_TEMPLATE.md

no changes added to commit (use "git add" and/or "git commit -a")
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (main) $ git push
To https://github.com/Gaspou22300/esilv-marketpulse-g05-t06
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/Gaspou22300/esilv-marketpulse-g05-t06'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (main) $ git pull
remote: Enumerating objects: 25, done.
remote: Counting objects: 100% (12/12), done.
remote: Compressing objects: 100% (5/5), done.
remote: Total 25 (delta 8), reused 7 (delta 7), pack-reused 13 (from 1)
Unpacking objects: 100% (25/25), 6.19 KiB | 1.24 MiB/s, done.
From https://github.com/Gaspou22300/esilv-marketpulse-g05-t06
   4cc1356..2d1ce6d  main                   -> origin/main
 * [new branch]      bennas                 -> origin/bennas
 * [new branch]      bennas_mohammed        -> origin/bennas_mohammed
 * [new branch]      gaspard-le_cam         -> origin/gaspard-le_cam
 * [new branch]      lina-bchibchi          -> origin/lina-bchibchi
 * [new branch]      manon-gay              -> origin/manon-gay
 * [new branch]      revert-1-gaspard-le_cam  -> origin/revert-1-gaspard-le_cam 
hint: You have divergent branches and need to specify how to reconcile them.
hint: You can do so by running one of the following commands sometime before
hint: your next pull:
hint:
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
hint:
hint: You can replace "git config" with "git config --global" to set a default
hint: preference for all repositories. You can also pass --rebase, --no-rebase,
hint: or --ff-only on the command line to override the configured default per
hint: invocation.
fatal: Need to specify how to reconcile divergent branches.
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (main) $ git config pull.rebase false 
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (main) $ git pull
hint: Waiting for your editor to close the file... 

git config pull.rebase false 
^C
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (main) $ ^C
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (main) $ git status
On branch main
Your branch and 'origin/main' have diverged,
and have 2 and 7 different commits each, respectively.
  (use "git pull" if you want to integrate the remote branch with yours)

All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

Changes to be committed:
        new file:   ../test_branch_bennas.txt
        new file:   ../test_branch_lina.bchibchi.txt
        new file:   ../test_branch_manon.gay.txt

Changes not staged for commit:
  (use "git add/rm <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        deleted:    ../../TEAM_TEMPLATE.md

@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (main) $ git pull
error: You have not concluded your merge (MERGE_HEAD exists).
hint: Please, commit your changes before merging.
fatal: Exiting because of unfinished merge.
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (main) $ git add deleted:    ../../TEAM_TEMPLATE.mdc^C
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence/gaspard-le_cam  (main) $ cd ..
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06/evidence (main) $ cd ..
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (main) $ git status
On branch main
Your branch and 'origin/main' have diverged,
and have 2 and 7 different commits each, respectively.
  (use "git pull" if you want to integrate the remote branch with yours)

All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

Changes to be committed:
        new file:   evidence/test_branch_bennas.txt
        new file:   evidence/test_branch_lina.bchibchi.txt
        new file:   evidence/test_branch_manon.gay.txt

Changes not staged for commit:
  (use "git add/rm <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        deleted:    TEAM_TEMPLATE.md

@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (main) $ git add TEAM_TEMPLATE.md
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (main) $ git statys
git: 'statys' is not a git command. See 'git --help'.

The most similar command is
        status
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (main) $ git status
On branch main
Your branch and 'origin/main' have diverged,
and have 2 and 7 different commits each, respectively.
  (use "git pull" if you want to integrate the remote branch with yours)

All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

Changes to be committed:
        deleted:    TEAM_TEMPLATE.md
        new file:   evidence/test_branch_bennas.txt
        new file:   evidence/test_branch_lina.bchibchi.txt
        new file:   evidence/test_branch_manon.gay.txt

@gas ➜ /workspaces/esilv-marketpulse-g05-t06 (main) $ git commit -m "Updated Files"
[main 2566f17] Updated Files
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (main) $ git status
On branch main
Your branch is ahead of 'origin/main' by 3 commits.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (main) $ git pull
Already up to date.
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (main) $ git push
Enumerating objects: 14, done.
Counting objects: 100% (14/14), done.
Delta compression using up to 2 threads
Compressing objects: 100% (8/8), done.
Writing objects: 100% (8/8), 1.60 KiB | 1.60 MiB/s, done.
Total 8 (delta 4), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (4/4), completed with 2 local objects.
To https://github.com/Gaspou22300/esilv-marketpulse-g05-t06
   2d1ce6d..2566f17  main -> main
@Gaspou22300 ➜ /workspaces/esilv-marketpulse-g05-t06 (main) $ 
