# Andy & Co.

Andy Yuan's portfolio: a front page, a visitor pass, a hallway with four rooms, project pages and a quarterly report.

## Change something

1. Edit `source/src.html`. Longer text for some older projects is in `source/data.json`.
2. Rebuild the page with `python3 source/build.py`.

Do not edit `index.html` by hand. The rebuild replaces it.

## Add a project

1. Put its images in `img/`.
2. In `source/src.html`, add it to `P` (title and card), to `BODY` (its page) and to its room in `D`.
3. Rebuild.

## Quarterly report

The text is in the `report()` function in `source/src.html`. The Subscribe button goes to Buttondown.
