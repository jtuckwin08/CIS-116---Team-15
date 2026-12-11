# Test Log – Password Manager


## Test results

| # | Test type | Steps / input | Expected result | Actual result | Pass? |
|---|---|---|---|---|---|
| 1 | Normal | `G`, site `example.com`, user `sam`, length `12`, symbols `y`, numbers `y` | A 12-character password is shown and saved | `ZGc3B&B#I99U` shown, "Password saved!" | Yes |
| 2 | Normal | `G`, length `10`, symbols `n`, numbers `n` | Letters-only password of length 10 | `lVdDTbshYe` | Yes |
| 3 | Normal | `G`, length `9`, symbols `n`, numbers `y` | Letters and numbers, length 9 | `wGOr3x7XY` | Yes |
| 4 | Normal | `G`, length `9`, symbols `y`, numbers `n` | Letters and symbols, length 9 | `c&HSxpMXQ` | Yes |
| 5 | Normal | `L`, then `A` | Every saved password is shown | All 4 entries shown with site, username and password | Yes |
| 6 | Normal | `L`, then `GIT` | Only the github entry (search ignores upper/lower case) | Only github shown | Yes |
| 7 | Normal | `D`, then `2` | The 2nd entry is removed and the file is updated | "github password deleted."; github no longer in `passwords.txt` | Yes |
| 8 | Menu | Enter `X`, then just press Enter | Error message and the menu repeats | "Invalid choice. Please try again." both times | Yes |
| 9 | Menu | Enter lowercase `g`, then `q` | Works the same as `G` and `Q` | Generated a password and quit normally | Yes |
| 10 | Invalid input | Length: `abc` | Asks again | "Please enter a number." | Yes |
| 11 | Invalid input | Length: `5`, then `100` | Both rejected (allowed range is 8–50) | "Password length must be between 8 and 50." twice | Yes |
| 12 | Invalid input | Symbols: `maybe`; numbers: `x` | Asks again until `y` or `n` | "Please enter y or n." each time | Yes |
| 13 | Invalid input | `D`, then `9` (only 4 entries) | Rejected, nothing deleted | "That number is not on the list." | Yes |
| 14 | Invalid input | `D`, then `abc` | Rejected, no crash | "Please enter a number." | Yes |
| 15 | Edge case | `L`, search for `zzz` | "No matching entries found." | Message shown once | Yes |
| 16 | Edge case | `L` and `D` when there are no saved passwords | Message shown, no crash | "There are no saved passwords." and "There are no passwords to delete." | Yes |
| 17 | Persistence | Generate passwords, `Q`, run the program again, `L` then `A` | The saved passwords are still there | All saved entries listed after restarting | Yes |
| 18 | Missing file | Delete `passwords.txt` and start the program | Starts with an empty list, no crash | "No saved passwords found yet." | Yes |
| 19 | Bad data | `passwords.txt` contains `a\|b\|c`, `junk line`, `x\|y`, `ok\|ok2\|ok3` | Good lines are loaded and bad lines do not crash the program | 2 good entries loaded, bad lines skipped | Yes |
| 20 | Bad data | Same file as test 19, then generate a new password | Bad lines are kept or the user is warned | The bad lines were removed from the file with no warning | **No** |
| 21 | Invalid input | Site name `my\|site` | Rejected, or saved correctly | Saved as `my\|site\|sam\|password`. On the next run the line is skipped and the entry is lost | **No** |
| 22 | Invalid input | Press Enter for the site name and username | Rejected | Accepted; saved as `\|\|password` | **No** |
| 23 | Edge case | Generate length 8 with symbols `y` 500 times | Every password has a symbol | 205 of 500 had no symbol. With numbers `y`, 115 of 500 had no number | **No** |

## Failed tests and fixes

| Test | Problem | Planned fix |
|---|---|---|
| 20 | Unreadable lines disappear when the file is saved | Count the bad lines when loading, warn the user, and copy them to `bad_data.txt` |
| 21 | `\|` in the site or username breaks the file | Reject text containing `\|` when asking for the site and username |
| 22 | Empty site and username accepted | Keep asking until something is entered |
| 23 | Symbols or numbers may be missing | Add one random symbol and/or number first, then fill the rest of the password |
