# Shop bag loop: annotated rounds

Screens trimmed to the message lines. Times are seconds since the first line shown. Source: ttyrec replays of beginnerplayer (two games) and bobapplepie.

## 1. First observed round (beginnerplayer, Pameunpeuk's delicatessen, Minetown, T3417-3421)

The bag holds 4,000+ gold. Dropping it in the shop turns that gold into credit (+3,464). The shopkeeper offers 101 gold for the other contents; the hero says yes and gets 101 in cash. Picking the bag up takes the 3,464 credit back, then the contents are bought back for 411 out of the remaining credit. Net per round: +101 gold, -411 credit, 3 turns.

```
   0.5s  T3417 $0 What do you want to drop? [aim-pt-vEIJWX or ?*] dy bar into the bag. y bar (for sale, 13 zorkmids)e)s)t hand)
   0.7s  T3417 $0 You drop a bag containing 28 items. 3464 zorkmids added to your credit; total i s now 6721 zorkmids.- y bar (for sale, 13 zorkmids)e)s)t hand)
   1.2s  T3417 $0 Pameunpeuk offers 101 gold pieces for your items in your bag. Sell them? [ynaq] (n) y bar (for sale, 13 zorkmids)e)s)t hand)
   2.1s  T3417 $101 Pameunpeuk offers 101 gold pieces for your items in your bag. Sell them? [ynaq] (n) y bar (for sale, 13 zorkmids)e)s)t hand)
   2.1s  T3418 $101 You sold the contents of a bag for 101 gold pieces. (n) y bar (for sale, 13 zorkmids)e)s)t hand)
   2.5s  T3418 $101 Your credit is reduced by 3464 zorkmids. (n) y bar (for sale, 13 zorkmids)e)s)t hand)
   2.5s  T3418 $101 Your credit is reduced by 3464 zorkmids. "For you, esteemed lady; only 411 zork mids for the contents of this bag." y bar (for sale, 13 zorkmids)e)s)t
   2.5s  T3418 $101 Your credit is reduced by 3464 zorkmids. "For you, esteemed lady; only 411 zor- r the contents of this bag." y bar (for sale, 13 zorkmids)e)s)t hand)
   3.4s  T3419 $101 v - a bag containing 28 items (contents, 411 zorkmids). r the contents of this bag." y bar (for sale, 13 zorkmids)e)s)t hand)
   4.7s  T3419 $101 The price is deducted from your credit. You bought the contents of your bag for 411 gold pieces. y bar (for sale, 13 zorkmids)e)s)t hand)
   4.7s  T3419 $101 The price is deducted from your credit. You bought the contents of your bag fo- ld pieces. y bar (for sale, 13 zorkmids)e)s)t hand)
   4.7s  T3420 $101 "Thank you for shopping in Pameunpeuk's delicatessen!" ld pieces. y bar (for sale, 13 zorkmids)e)s)t hand)
   5.2s  T3420 $101 What do you want to drop? [$aim-pt-vEIJWX or ?*] ld pieces. y bar (for sale, 13 zorkmids)e)s)t hand)
   5.3s  T3420 $101 You drop a bag containing 28 items. ld pieces. y bar (for sale, 13 zorkmids)e)s)t hand)
   5.3s  T3420 $101 You drop a bag containing 28 items. 3464 zorkmids added to your credit; total i s now 6310 zorkmids.- y bar (for sale, 13 zorkmids)e)s)t hand)
   5.7s  T3420 $101 Pameunpeuk offers 101 gold pieces for your items in your bag. Sell them? [ynaq] (n) y bar (for sale, 13 zorkmids)e)s)t hand)
   6.8s  T3420 $202 Pameunpeuk offers 101 gold pieces for your items in your bag. Sell them? [ynaq] (n) y bar (for sale, 13 zorkmids)e)s)t hand)
   6.8s  T3421 $202 You sold the contents of a bag for 101 gold pieces. (n) y bar (for sale, 13 zorkmids)e)s)t hand)
   6.8s  T3421 $202 You sold the contents of a bag for 101 gold pieces. You hear someone praising T he Lady. y bar (for sale, 13 zorkmids)e)s)t hand)
   7.0s  T3421 $202 Your credit is reduced by 3464 zorkmids. "For you, good lady; only 411 zorkmids for the contents of this bag." y bar (for sale, 13 zorkmids)e)s)t hand
   7.0s  T3421 $202 Your credit is reduced by 3464 zorkmids. "For you, good lady; only 411 zorkmid- e contents of this bag." y bar (for sale, 13 zorkmids)e)s)t hand)
```

## 2. A full round, mid-burst (T3603-3607)

The same steps with 29 items: credit total 8,613 after the drop (base 4,372 + 4,241 from the gold in the bag), sale 113 gold, pickup removes 4,241, buy-back 458 from credit, next drop shows total 8,155. Base credit falls 458 per round; cash rises 113 per round.

```
   0.5s  T3603 $1212 What do you want to drop? [$aim-pt-vEIJWX or ?*] what?type of objects?d! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   0.8s  T3603 $1212 You drop a bag containing 29 items. what?type of objects?d! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   0.8s  T3603 $1212 You drop a bag containing 29 items. 4241 zorkmids added to your credit; total i s now 8613 zorkmids.- 1 gold piecesle, 13 zorkmids)e)s)t hand)
   1.3s  T3603 $1212 Pameunpeuk offers 113 gold pieces for your items in your bag. Sell them? [ynaq] (n) 1 gold piecesle, 13 zorkmids)e)s)t hand)
   2.1s  T3603 $1325 Pameunpeuk offers 113 gold pieces for your items in your bag. Sell them? [ynaq] (n) 1 gold piecesle, 13 zorkmids)e)s)t hand)
   2.1s  T3604 $1325 You sold the contents of a bag for 113 gold pieces. (n) 1 gold piecesle, 13 zorkmids)e)s)t hand)
   4.1s  T3604 $1325 Your wallet contains 1325 zorkmids. (n) 1 gold piecesle, 13 zorkmids)e)s)t hand)
   4.1s  T3604 $1325 Your wallet contains 1325 zorkmids. You have 8613 zorkmids credit at Pameunpeuk 's delicatessen. 1 gold piecesle, 13 zorkmids)e)s)t hand)
   4.1s  T3604 $1325 Your wallet contains 1325 zorkmids. You have 8613 zorkmids credit at Pameunpeu- t owe any gold here. 1 gold piecesle, 13 zorkmids)e)s)t hand)
   5.0s  T3604 $1325 You have 546 zorkmids credit at Abitibi's general store. t owe any gold here. 1 gold piecesle, 13 zorkmids)e)s)t hand)
   5.5s  T3604 $1325 t owe any gold here. 1 gold piecesle, 13 zorkmids)e)s)t hand)
   5.5s  T3604 $1325 Your credit is reduced by 4241 zorkmids. t owe any gold here. 1 gold piecesle, 13 zorkmids)e)s)t hand)
   5.5s  T3604 $1325 Your credit is reduced by 4241 zorkmids. "For you, good lady; only 458 zorkmids for the contents of this bag." 1 gold piecesle, 13 zorkmids)e)s)t hand
   5.5s  T3604 $1325 Your credit is reduced by 4241 zorkmids. "For you, good lady; only 458 zorkmid- e contents of this bag." 1 gold piecesle, 13 zorkmids)e)s)t hand)
   5.7s  T3605 $1325 v - a bag containing 29 items (contents, 458 zorkmids). e contents of this bag." 1 gold piecesle, 13 zorkmids)e)s)t hand)
   7.1s  T3605 $1325 You bought the contents of your bag for 458 gold pieces. e is deducted from your credit. 1 gold piecesle, 13 zorkmids)e)s)t hand)
   7.1s  T3606 $1325 You bought the contents of your bag for 458 gold pieces. "Thank you for shoppin g in Pameunpeuk's delicatessen!" 1 gold piecesle, 13 zorkmids)e)s)t ha
   7.6s  T3606 $1325 What do you want to drop? [$aim-pt-vEIJWX or ?*] g in Pameunpeuk's delicatessen!" 1 gold piecesle, 13 zorkmids)e)s)t hand)
   7.7s  T3606 $1325 You drop a bag containing 29 items. g in Pameunpeuk's delicatessen!" 1 gold piecesle, 13 zorkmids)e)s)t hand)
   7.7s  T3606 $1325 You drop a bag containing 29 items. 4241 zorkmids added to your credit; total i s now 8155 zorkmids.- 1 gold piecesle, 13 zorkmids)e)s)t hand)
   7.8s  T3606 $1325 Pameunpeuk offers 113 gold pieces for your items in your bag. Sell them? [ynaq] (n) 1 gold piecesle, 13 zorkmids)e)s)t hand)
   8.2s  T3606 $1438 Pameunpeuk offers 113 gold pieces for your items in your bag. Sell them? [ynaq] (n) 1 gold piecesle, 13 zorkmids)e)s)t hand)
   8.2s  T3607 $1438 You sold the contents of a bag for 113 gold pieces. (n) 1 gold piecesle, 13 zorkmids)e)s)t hand)
   9.8s  T3607 $1438 Your credit is reduced by 4241 zorkmids. (n) 1 gold piecesle, 13 zorkmids)e)s)t hand)
   9.8s  T3607 $1438 Your credit is reduced by 4241 zorkmids. "For you, honored lady; only 458 zorkm ids for the contents of this bag." 1 gold piecesle, 13 zorkmids)e)s)t 
   9.8s  T3607 $1438 Your credit is reduced by 4241 zorkmids. "For you, honored lady; only 458 zork-  the contents of this bag." 1 gold piecesle, 13 zorkmids)e)s)t hand)
```

## 3. The cat carries the bag out of the shop: credit is kept (T3577-3600)

The large cat picks up the bag (still holding the 4,241 gold) and drops it outside the door at (39,5)-(39,7). The hero picks it up outside, walks back in ("Welcome again") and drops it again. The credit created by the first drop was never taken back, so the next drop shows 8,613 instead of 4,372. This is the credit-cloning step, done by the pet.

```
   0.0s  T3577 $1212 The large cat picks up a bag containing 28 items. he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   1.8s  T3577 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   1.8s  T3578 $1212 Q - a homunculus corpse. he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   3.8s  T3579 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   4.6s  T3580 $1212 The large cat drops a bag containing 28 items. he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   5.5s  T3580 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   6.0s  T3581 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   6.1s  T3582 $1212 You stop. Your large cat is in the way! he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   7.2s  T3583 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   8.0s  T3584 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   8.7s  T3585 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   9.2s  T3586 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
   9.7s  T3587 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  10.4s  T3588 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  10.9s  T3589 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  11.6s  T3590 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  12.0s  T3591 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  12.3s  T3592 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  12.6s  T3593 $1212 "Aloha, beginnerplayer! Welcome again to Pameunpeuk's delicatessen!" he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  13.0s  T3594 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  13.4s  T3595 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  13.8s  T3596 $1212 You swap places with your large cat. he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  14.5s  T3596 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  14.5s  T3597 $1212 The large cat drops a bag containing 28 items. he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  15.1s  T3597 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  15.1s  T3598 $1212 You see here a bag containing 28 items. he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  15.3s  T3598 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  15.3s  T3599 $1212 v - a bag containing 28 items. he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  16.8s  T3599 $1212 he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
  16.8s  T3600 $1212 "Aloha, beginnerplayer! Welcome again to Pameunpeuk's delicatessen!" he homunculus is killed! 1 gold piecesle, 13 zorkmids)e)s)t hand)
```

## 4. The shopkeeper runs dry; the hero banks the cash and leaves (T3627-3640)

The offer falls to "only 21 gold pieces": the shopkeeper has almost no cash left. The hero puts the 2,137 gold into the bag and walks out of the shop to the next one (Izchak's lighting store at T3650).

```
   0.0s  T3627 $2116 You bought the contents of your bag for 458 gold pieces. "Thank you for shoppin g in Pameunpeuk's delicatessen!" 1 gold piecesle, 13 zorkmids)e)s)t ha
   0.5s  T3627 $2116 Your wallet contains 2116 zorkmids, and you have 4241 more stashed away in your pack. 1 gold piecesle, 13 zorkmids)e)s)t hand)
   0.5s  T3627 $2116 Your wallet contains 2116 zorkmids, and you have 4241 more stashed away in your-  1 gold piecesle, 13 zorkmids)e)s)t hand)
   1.7s  T3627 $2116 You have 708 zorkmids credit at Pameunpeuk's delicatessen.  1 gold piecesle, 13 zorkmids)e)s)t hand)
   1.7s  T3627 $2116 You have 708 zorkmids credit at Pameunpeuk's delicatessen. You don't owe any g- . 1 gold piecesle, 13 zorkmids)e)s)t hand)
   2.3s  T3627 $2116 You have 546 zorkmids credit at Abitibi's general store. . 1 gold piecesle, 13 zorkmids)e)s)t hand)
   2.5s  T3627 $2116 What do you want to drop? [$aim-pt-vEIJWX or ?*] . 1 gold piecesle, 13 zorkmids)e)s)t hand)
   2.6s  T3627 $2116 You drop a bag containing 29 items. . 1 gold piecesle, 13 zorkmids)e)s)t hand)
   2.6s  T3627 $2116 You drop a bag containing 29 items. 4241 zorkmids added to your credit; total i s now 4949 zorkmids.- 1 gold piecesle, 13 zorkmids)e)s)t hand)
   2.9s  T3627 $2116 Pameunpeuk offers only 21 gold pieces for your items in your bag. Sell them? [y naq] (n) 1 gold piecesle, 13 zorkmids)e)s)t hand)
   3.3s  T3627 $2137 Pameunpeuk offers only 21 gold pieces for your items in your bag. Sell them? [y naq] (n) 1 gold piecesle, 13 zorkmids)e)s)t hand)
   3.3s  T3628 $2137 You sold the contents of a bag for 21 gold pieces. naq] (n) 1 gold piecesle, 13 zorkmids)e)s)t hand)
   4.2s  T3628 $2137 Your credit is reduced by 4241 zorkmids. naq] (n) 1 gold piecesle, 13 zorkmids)e)s)t hand)
   4.2s  T3628 $2137 Your credit is reduced by 4241 zorkmids. "For you, most gracious lady; only 458 zorkmids for the contents of this bag." 1 gold piecesle, 13 zorkmids)e
   4.2s  T3628 $2137 Your credit is reduced by 4241 zorkmids. "For you, most gracious lady; only 45- ds for the contents of this bag." 1 gold piecesle, 13 zorkmids)e)s)t h
   4.5s  T3629 $2137 v - a bag containing 29 items (contents, 458 zorkmids). ds for the contents of this bag." 1 gold piecesle, 13 zorkmids)e)s)t hand)
   5.7s  T3629 $2137 You bought the contents of your bag for 458 gold pieces. e is deducted from your credit. 1 gold piecesle, 13 zorkmids)e)s)t hand)
   5.7s  T3630 $2137 You bought the contents of your bag for 458 gold pieces. "Thank you for shoppin g in Pameunpeuk's delicatessen!" 1 gold piecesle, 13 zorkmids)e)s)t ha
  17.7s  T3637 $0 You put 2137 gold pieces into the bag. what?type of objects?catessen!" 37 gold piecese, 13 zorkmids)e)s)t hand)
```

## 5. The second game of the same account, Eed-morra's hardware store (bag called "oil?", T6455-6465)

The same cycle in another shop with the same bag; the pet also carries the bag around here (see the keyword scan: 24 pet bag pick-ups and drops).

```
   3.7s  T6455 $0 What do you want to drop? [abdfm-pru-wzCFHIK-NP-UW-Y or ?*] ut what type of objects?il?? ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
   4.2s  T6455 $0 You drop an uncursed bag called oil? containing 34 items. ut what type of objects?il?? ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
   4.2s  T6455 $0 You drop an uncursed bag called oil? containing 34 items. 4070 zorkmids added t o your credit; total is now 14407 zorkmids.- ──┐ ┌─┤····│ ┌─── ──┬┘···
   4.9s  T6455 $0 Eed-morra offers 266 gold pieces for your bag called oil? and its contents. Sel l them? [ynaq] (n) ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
   6.2s  T6455 $266 Eed-morra offers 266 gold pieces for your bag called oil? and its contents. Sel l them? [ynaq] (n) ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
   6.2s  T6455 $266 You sold the contents of your uncursed bag called oil? for 266 gold pieces. l them? [ynaq] (n) ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
   6.2s  T6455 $266 You sold the contents of your uncursed bag called oil? for 266 gold pieces. You r movements are now unencumbered. ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘·····
   6.2s  T6455 $266 You sold the contents of your uncursed bag called oil? for 266 gold pieces. Yo- ents are now unencumbered. ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
   7.2s  T6456 $266 The large cat drops a bullwhip. ents are now unencumbered. ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
   9.1s  T6456 $266 Your credit is reduced by 4070 zorkmids. "For you, honored lady; only 762 zork-  this bag called oil? and its contents." ──┐ ┌─┤····│ ┌─── ──┬┘·····└─
  10.7s  T6456 $266 Your movements are slowed slightly because of your load. unpaid, 762 zorkmids). ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  10.7s  T6457 $266 Your movements are slowed slightly because of your load. Your large cat steps r eluctantly onto a cursed orange gem. ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘··
  13.7s  T6457 $266 You bought an uncursed bag called oil? and its contents for 762 gold pieces. e is deducted from your credit. ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  13.7s  T6459 $266 You bought an uncursed bag called oil? and its contents for 762 gold pieces. "T hank you for shopping in Eed-morra's hardware store!" ──┐ ┌─┤····│ ┌──
  14.4s  T6459 $266 What do you want to drop? [$abdfm-pru-wzCFHIK-NP-UW-Y or ?*] hank you for shopping in Eed-morra's hardware store!" ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘····
  14.6s  T6459 $266 You drop an uncursed bag called oil? containing 34 items. hank you for shopping in Eed-morra's hardware store!" ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘·······
  14.6s  T6459 $266 You drop an uncursed bag called oil? containing 34 items. 4070 zorkmids added t o your credit; total is now 13645 zorkmids.- ──┐ ┌─┤····│ ┌─── ──┬┘···
  15.2s  T6459 $266 Eed-morra offers 266 gold pieces for your bag called oil? and its contents. Sel l them? [ynaq] (n) ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  16.4s  T6459 $532 Eed-morra offers 266 gold pieces for your bag called oil? and its contents. Sel l them? [ynaq] (n) ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  16.4s  T6459 $532 You sold the contents of your uncursed bag called oil? for 266 gold pieces. l them? [ynaq] (n) ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  16.4s  T6460 $532 You sold the contents of your uncursed bag called oil? for 266 gold pieces. You r movements are now unencumbered. ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘·····
  18.9s  T6460 $532 Your credit is reduced by 4070 zorkmids. s. Continue? [ynq] (q) ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  18.9s  T6460 $532 Your credit is reduced by 4070 zorkmids. "For you, good lady; only 762 zorkmids for this bag called oil? and its contents." ──┐ ┌─┤····│ ┌─── ──┬┘····
  18.9s  T6460 $532 Your credit is reduced by 4070 zorkmids. "For you, good lady; only 762 zorkmid- is bag called oil? and its contents." ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘·
  20.2s  T6461 $532 Your movements are slowed slightly because of your load. unpaid, 762 zorkmids). ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  21.1s  T6461 $532 What do you want to drop? [$abdfm-pru-wzCFHIK-NP-UW-Y or ?*] unpaid, 762 zorkmids). ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  21.3s  T6461 $532 You drop an uncursed bag called oil? containing 34 items (unpaid, 762 zorkmids)- unpaid, 762 zorkmids). ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  22.1s  T6461 $532 4070 zorkmids added to your credit; total is now 13645 zorkmids. unpaid, 762 zorkmids). ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  22.1s  T6461 $532 4070 zorkmids added to your credit; total is now 13645 zorkmids. Your movements are now unencumbered. ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  22.1s  T6461 $532 4070 zorkmids added to your credit; total is now 13645 zorkmids. Your movement- w unencumbered. ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  25.7s  T6462 $532 Your credit is reduced by 4070 zorkmids. "For you, good lady; only 762 zorkmids for this bag called oil? and its contents." ──┐ ┌─┤····│ ┌─── ──┬┘····
  25.7s  T6462 $532 Your credit is reduced by 4070 zorkmids. "For you, good lady; only 762 zorkmid- is bag called oil? and its contents." ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘·
  26.8s  T6463 $532 Your movements are slowed slightly because of your load. unpaid, 762 zorkmids). ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  28.7s  T6463 $532 You bought an uncursed bag called oil? and its contents for 762 gold pieces. e is deducted from your credit. ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  28.7s  T6465 $532 You bought an uncursed bag called oil? and its contents for 762 gold pieces. "T hank you for shopping in Eed-morra's hardware store!" ──┐ ┌─┤····│ ┌──
  29.4s  T6465 $532 What do you want to drop? [$abdfm-pru-wzCFHIK-NP-UW-Y or ?*] hank you for shopping in Eed-morra's hardware store!" ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘····
  31.3s  T6465 $532 You drop an uncursed bag called oil? containing 34 items. hank you for shopping in Eed-morra's hardware store!" ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘·······
  31.3s  T6465 $532 You drop an uncursed bag called oil? containing 34 items. 4070 zorkmids added t o your credit; total is now 12883 zorkmids.- ──┐ ┌─┤····│ ┌─── ──┬┘···
  31.8s  T6465 $532 Eed-morra offers 266 gold pieces for your bag called oil? and its contents. Sel l them? [ynaq] (n) ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  33.1s  T6465 $798 Eed-morra offers 266 gold pieces for your bag called oil? and its contents. Sel l them? [ynaq] (n) ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
  33.1s  T6465 $798 You sold the contents of your uncursed bag called oil? for 266 gold pieces. l them? [ynaq] (n) ──┐ ┌─┤····│ ┌─── ──┬┘·····└──┘········│
```

## 6. bobapplepie with a sack of gems (Akureyri's general store, Minetown, T5252-5257)

Sacks of gems: the shopkeeper pays 1,685 then 1,394 gold for the contents; the hero buys the sack back for 4,577, partly from credit. When the credit is erased the hero cannot pay ("You don't have enough gold ... Maybe you have some gold stashed away?") and the burst stops.

```
   0.0s  T5252 $705 he large cat drops an uncursed dwarvish mattock. D - an uncursed pearl ring........m......rs.............-#
   6.0s  T5252 $705 You put an uncursed agate stone into the sack. Put in what?type of objects?d *@ Rings ('=')n to be Uncursed
   6.0s  T5252 $705 You put an uncursed agate stone into the sack. You put an uncursed citrine ston e into the sack. Rings ('=')n to be Uncursed
   6.0s  T5252 $705 You put an uncursed agate stone into the sack. You put an uncursed citrine stoY ou put an uncursed fluorite stone into the sack. Rings ('=')n to be Un
   6.0s  T5252 $705 You put an uncursed agate stone into the sack. You put an uncursed citrine sto- an uncursed fluorite stone into the sack. Rings ('=')n to be Uncursed
   6.4s  T5252 $705 You put an uncursed opal into the sack. an uncursed fluorite stone into the sack. Rings ('=')n to be Uncursed
   6.4s  T5252 $705 You put an uncursed opal into the sack. The large cat picks up an uncursed dwar vish mattock. Rings ('=')n to be Uncursed
   6.9s  T5252 $705 What do you want to drop? [$a-ce-ioqsyzDEJN-SWZ or ?*] vish mattock. Rings ('=')n to be Uncursed
   7.0s  T5252 $705 You drop an uncursed sack containing 11 items. 1947 zorkmids added to your cred it; total is now 7521 zorkmids.- Rings ('=')n to be Uncursed
   8.0s  T5252 $705 Akureyri offers 1685 gold pieces for your sack and its contents. Sell them? [yn aq] (n) Rings ('=')n to be Uncursed
   9.8s  T5252 $2390 Akureyri offers 1685 gold pieces for your sack and its contents. Sell them? [yn aq] (n) Rings ('=')n to be Uncursed
   9.8s  T5253 $2390 You sold the contents of your uncursed sack for 1685 gold pieces. aq] (n) Rings ('=')n to be Uncursed
  10.4s  T5253 $2390 Your credit is reduced by 1947 zorkmids. aq] (n) Rings ('=')n to be Uncursed
  10.4s  T5253 $2390 Your credit is reduced by 1947 zorkmids. "For you, good sir; only 4577 zorkmids for this sack and its contents." Rings ('=')n to be Uncursed
  10.4s  T5253 $2390 Your credit is reduced by 1947 zorkmids. "For you, good sir; only 4577 zorkmid- is sack and its contents." Rings ('=')n to be Uncursed
  11.3s  T5253 $2390 o - an uncursed sack containing 11 items (unpaid, 4577 zorkmids). is sack and its contents." Rings ('=')n to be Uncursed
  11.7s  T5253 $2390 Pay for which items?ts contents." Rings ('=')n to be Uncursed
  12.3s  T5253 $2390 Pay for which items?ts contents." Rings ('=')n to be Uncursed +
  12.4s  T5253 $2390 Pay for which items?ts contents." Rings ('=')n to be Uncursed
  14.2s  T5253 $2390 You bought an uncursed sack and its contents for 4577 gold pieces. e is deducted from your credit. Rings ('=')n to be Uncursed
  14.2s  T5254 $2390 You bought an uncursed sack and its contents for 4577 gold pieces. "Thank you f or shopping in Akureyri's general store!" Rings ('=')n to be Uncursed
  14.8s  T5254 $2390 What do you want to drop? [$a-ce-ioqsyzDEJN-SWZ or ?*] or shopping in Akureyri's general store!" Rings ('=')n to be Uncursed
  14.9s  T5254 $2390 You drop an uncursed sack containing 11 items. 1947 zorkmids added to your cred it; total is now 2944 zorkmids.- Rings ('=')n to be Uncursed
  15.7s  T5254 $2390 Akureyri offers only 1394 gold pieces for your sack and its contents. Sell them ? [ynaq] (n) Rings ('=')n to be Uncursed
  17.1s  T5254 $3784 Akureyri offers only 1394 gold pieces for your sack and its contents. Sell them ? [ynaq] (n) Rings ('=')n to be Uncursed
  17.1s  T5254 $3784 You sold the contents of your uncursed sack for 1394 gold pieces. ? [ynaq] (n) Rings ('=')n to be Uncursed
  17.7s  T5254 $3784 Your credit is reduced by 1947 zorkmids. ? [ynaq] (n) Rings ('=')n to be Uncursed
  17.7s  T5254 $3784 Your credit is reduced by 1947 zorkmids. "For you, good sir; only 4577 zorkmids for this sack and its contents." Rings ('=')n to be Uncursed
  17.7s  T5254 $3784 Your credit is reduced by 1947 zorkmids. "For you, good sir; only 4577 zorkmid- is sack and its contents." Rings ('=')n to be Uncursed
  18.4s  T5255 $3784 o - an uncursed sack containing 11 items (unpaid, 4577 zorkmids). is sack and its contents." Rings ('=')n to be Uncursed
  18.8s  T5255 $3784 Pay for which items?ts contents." Rings ('=')n to be Uncursed
  19.3s  T5255 $3784 Pay for which items?ts contents." Rings ('=')n to be Uncursed +
  19.4s  T5255 $3784 Pay for which items?ts contents." Rings ('=')n to be Uncursed
  19.4s  T5255 $204 The price is partially covered by your credit. Pay for which items?ts contents." Rings ('=')n to be Uncursed
  19.4s  T5255 $204 The price is partially covered by your credit. You bought an uncursed sack and its contents for 4577 gold pieces. Rings ('=')n to be Uncursed
  19.4s  T5255 $204 The price is partially covered by your credit. You bought an uncursed sack and- tents for 4577 gold pieces. Rings ('=')n to be Uncursed
  20.2s  T5256 $204 "Thank you for shopping in Akureyri's general store!" tents for 4577 gold pieces. Rings ('=')n to be Uncursed
  20.6s  T5256 $204 What do you want to drop? [$a-ce-ioqsyzDEJN-SWZ or ?*] tents for 4577 gold pieces. Rings ('=')n to be Uncursed
  20.6s  T5256 $204 You drop an uncursed sack containing 11 items. tents for 4577 gold pieces. Rings ('=')n to be Uncursed
  20.6s  T5256 $204 You drop an uncursed sack containing 11 items. You have established 1947 zorkmi ds credit.- Rings ('=')n to be Uncursed
  20.7s  T5256 $204 Akureyri offers 1685 gold pieces for your sack and its contents. Sell them? [yn aq] (n) Rings ('=')n to be Uncursed
  22.4s  T5256 $1889 Akureyri offers 1685 gold pieces for your sack and its contents. Sell them? [yn aq] (n) Rings ('=')n to be Uncursed
  22.4s  T5256 $1889 You sold the contents of your uncursed sack for 1685 gold pieces. aq] (n) Rings ('=')n to be Uncursed
  23.1s  T5256 $1889 Your credit is erased. aq] (n) Rings ('=')n to be Uncursed
  23.1s  T5256 $1889 Your credit is erased. "For you, esteemed sir; only 4577 zorkmids for this sack and its contents." Rings ('=')n to be Uncursed
  23.1s  T5256 $1889 Your credit is erased. "For you, esteemed sir; only 4577 zorkmids for this sac- s contents." Rings ('=')n to be Uncursed
  23.7s  T5257 $1889 o - an uncursed sack containing 11 items (unpaid, 4577 zorkmids). s contents." Rings ('=')n to be Uncursed
  24.2s  T5257 $1889 You don't have enough gold to buy any of the items you've picked. Maybe you hav e some gold stashed away? Rings ('=')n to be Uncursed
```

## 7. The cash is spent on protection (beginnerplayer, T4871-4874)

With 14,423 gold on hand the hero buys protection from the priestess three times in four turns, for 8,241, 2,091 and 2,181 gold.

```
   1.9s  T4871 $14423 The priestess of The Lady asks you for a contribution for the temple.- ut what?type of objects?ack?0···)·· · lichen corpse called sack··ont▒ining·····
   2.4s  T4871 $14423 How much will you offer (suggested: 4120 or 8240)? ut what?type of objects?ack?0···)·· · lichen corpse called sack··ont▒ining···········
   4.5s  T4871 $14423 How much will you offer (suggested: 4120 or 8240)? 8 ut what?type of objects?ack?0···)·· · lichen corpse called sack··ont▒ining···········
   4.8s  T4871 $14423 How much will you offer (suggested: 4120 or 8240)? 82 ut what?type of objects?ack?0···)·· · lichen corpse called sack··ont▒ining···········
   5.3s  T4871 $14423 How much will you offer (suggested: 4120 or 8240)? 824 ut what?type of objects?ack?0···)·· · lichen corpse called sack··ont▒ining···········
   5.6s  T4871 $14423 How much will you offer (suggested: 4120 or 8240)? 8241 ut what?type of objects?ack?0···)·· · lichen corpse called sack··ont▒ining···········
   7.1s  T4872 $6182 You give the priestess of The Lady 8241 zorkmids. "Thou hast been rewarded for thy devotion." lichen corpse called sack··ont▒ining···········
  15.7s  T4872 $6182 The priestess of The Lady asks you for a contribution for the temple.- thy devotion." lichen corpse called sack··ont▒ining···········
  16.4s  T4872 $6182 How much will you offer (suggested: 1045 or 2090)? thy devotion." lichen corpse called sack··ont▒ining···········
  17.2s  T4872 $6182 How much will you offer (suggested: 1045 or 2090)? 2 thy devotion." lichen corpse called sack··ont▒ining···········
  17.3s  T4872 $6182 How much will you offer (suggested: 1045 or 2090)? 20 thy devotion." lichen corpse called sack··ont▒ining···········
  17.9s  T4872 $6182 How much will you offer (suggested: 1045 or 2090)? 209 thy devotion." lichen corpse called sack··ont▒ining···········
  18.0s  T4872 $6182 How much will you offer (suggested: 1045 or 2090)? 2091 thy devotion." lichen corpse called sack··ont▒ining···········
  20.0s  T4873 $4091 You give the priestess of The Lady 2091 zorkmids. "Thou hast been rewarded for thy devotion." lichen corpse called sack··ont▒ining···········
  24.8s  T4873 $4091 The priestess of The Lady asks you for a contribution for the temple.- thy devotion." lichen corpse called sack··ont▒ining···········
  25.4s  T4873 $4091 How much will you offer (suggested: 1090 or 2180)? thy devotion." lichen corpse called sack··ont▒ining···········
  26.2s  T4873 $4091 How much will you offer (suggested: 1090 or 2180)? 2 thy devotion." lichen corpse called sack··ont▒ining···········
  26.6s  T4873 $4091 How much will you offer (suggested: 1090 or 2180)? 21 thy devotion." lichen corpse called sack··ont▒ining···········
  27.6s  T4873 $4091 How much will you offer (suggested: 1090 or 2180)? 218 thy devotion." lichen corpse called sack··ont▒ining···········
  28.4s  T4873 $4091 How much will you offer (suggested: 1090 or 2180)? 2181 thy devotion." lichen corpse called sack··ont▒ining···········
  28.9s  T4874 $1910 You give the priestess of The Lady 2181 zorkmids. "Thou hast been rewarded for thy devotion." lichen corpse called sack··ont▒ining···········
```
