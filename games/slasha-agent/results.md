# Results

Run on 21 December 2026 against the Slasha source from [vbuterin/slasha](https://github.com/vbuterin/slasha), served locally. Each level was tried with three ways of playing, up to two times: hold the line, hand the units to the game's combat control, then charge the marked enemy. A level counts as won if any try won it. The policy named on a win is the one that won. A loss means none of the tries won. The loss counts on a lost level are from the hold try.

Won 19 of 44.

## Tutorial

| Level | Result | Policy | Friendly losses | Enemy losses |
|---|---|---|---|---|
| 0 | won | hold | 0 | 1 |
| 1 | won | hold | 2 | 3 |
| 2 | won | hold | 4 | 12 |
| 3 | won | ai | 0 | 1 |
| 4 | won | hold | 1 | 1 |
| 5 | lost | | 8 | 4 |
| 6 | won | ai | 7 | 0 |
| 7 | lost | | 0 | 1 |
| 8 | lost | | 6 | 3 |
| 9 | lost | | 4 | 3 |

## Rebellion

| Level | Result | Policy | Friendly losses | Enemy losses |
|---|---|---|---|---|
| 0 | won | ai | 24 | 16 |
| 1 | won | ai | 13 | 7 |
| 2 | won | ai | 28 | 60 |
| 3 | won | ai | 11 | 15 |
| 4 | won | ai | 13 | 60 |
| 5 | lost | | 23 | 9 |
| 6 | lost | | 21 | 3 |
| 7 | lost | | 17 | 39 |
| 8 | lost | | 53 | 10 |
| 9 | lost | | 16 | 24 |
| 10 | won | ai | 5 | 21 |
| 11 | lost | | 23 | 20 |
| 12 | lost | | 13 | 7 |
| 13 | won | ai | 7 | 31 |
| 14 | won | ai | 32 | 42 |
| 15 | lost | | 27 | 0 |

## Nightfall

| Level | Result | Policy | Friendly losses | Enemy losses |
|---|---|---|---|---|
| 0 | lost | | 7 | 4 |
| 1 | won | ai | 7 | 8 |
| 2 | lost | | 14 | 5 |
| 3 | won | ai | 17 | 19 |
| 4 | won | hold | 20 | 18 |
| 5 | lost | | 9 | 0 |
| 6 | lost | | 22 | 0 |

## Foundation

| Level | Result | Policy | Friendly losses | Enemy losses |
|---|---|---|---|---|
| 0 | lost | | 15 | 9 |
| 1 | lost | | 19 | 9 |
| 2 | lost | | 11 | 1 |
| 3 | won | ai | 27 | 26 |
| 4 | lost | | 42 | 60 |
| 5 | won | ai | 17 | 12 |
| 6 | lost | | 58 | 55 |
| 7 | lost | | 20 | 4 |
| 8 | lost | | 32 | 39 |
| 9 | lost | | 32 | 19 |
| 10 | lost | | 85 | 1 |

The tutorial levels the agent lost are the ones that ask for a particular trick: splitting the enemy, marking one archer and running from a soldier, lining a catapult up with the fight, and keeping an archer out of another archer's sight. The later campaign levels that it lost include fights with reinforcements, and the last Foundation level, where the boss was still alive.
