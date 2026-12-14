# Bugs Fixed

| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
|---|---|---|---|---|---|
| 1 | round_up_kg | 2.3 returned 2 instead of 3 | int() removed decimal values | Replaced int() with math.ceil() | The test showed that 2.3 returned 2 instead of the expected 3. |
| 2 | discount_percent | Exactly 5000 did not get discount | Used > instead of >= | Changed > to >= | The test failed for an amount of exactly 5000 because no discount was applied. |
| 3 | chargeable_weight | Selected smaller weight instead of higher weight | Used min() instead of max() | Replaced min() with max() | The test showed that the smaller weight was selected instead of the higher weight. |
| 4 | parse_amount | Could not read amounts containing commas | Comma was not removed from text | Added replace(",", "") | The test failed when an amount containing a comma, such as 5,000, was entered. |
| 5 | add_line | Previous invoice items appeared in a new invoice | Used a shared default list | Changed lines=[] to lines=None and created a new list | The test showed that items from the first invoice were also appearing in the second invoice. |
| 6 | invoice_total | First invoice line was skipped | Loop started from index 1 | Changed loop to start from index 0 | The test showed that the first invoice item's amount was missing from the total. |