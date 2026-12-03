# file-integrity-checker

A python script that tells you if files got changed, deleted or added since the last time you checked.

This is the same idea as tools like tripwire and AIDE, just a tiny version. You save a "baseline" of sha256 hashes for a folder, and later you compare the folder against it. One changed byte means a totally different hash, so nothing slips through.

## usage

```
python3 integrity_checker.py baseline demo-files   # save the hashes to baseline.json
python3 integrity_checker.py check demo-files      # compare against it later
```

## about the demo files

`demo-files` is a made-up folder, pretend configs for a fake little website. Nothing in it is real. The `baseline.json` in this repo matches those files, so if you clone this and run `check` it should print "all good".

`example-output.txt` is a real capture from my test run. I made the baseline, then on purpose changed one file, deleted one and added a fake "hacker note", and the check caught all three. Then I put everything back and it said all good again.

## what I learned

- why hashing is used for integrity: you can't change a file without changing its hash
- os.walk for going through a folder tree
- this is the "integrity" part of the CIA triad, as an actual tool instead of an exam answer

## limits

- baseline.json is plain text sitting next to you, an attacker could just re-save it too. real tools sign the baseline or keep it on another machine
- reads whole files into memory, fine for small folders only
- doesn't watch in real time, you run it when you want to check
