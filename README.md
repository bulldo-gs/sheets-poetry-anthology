# Publish a poetry anthology from a spreadsheet

Two poets can give their work the same title. In *Tide Table*, both poems called “Low water” keep their own passages and credits. Pick Inés Vale from the contents, go back, then pick Noé Quill. Each opens a different poem.

[Read Tide Table in your browser](https://bulldo.gs/demos/poetry-anthology/tide-table.html) · [Download the editor workbook](https://bulldo.gs/demos/poetry-anthology/anthology-editor.xlsx) · [Download both offline books and all editable sources](https://bulldo.gs/demos/poetry-anthology/anthology-kit.zip)

## Read offline

Unzip the kit before opening **tide-table.html** or **night-windows.html** in a browser. Each book contains its own story engine. The contents lead to every poem and back to the workbook beside the HTML. The example author homepages use a reserved example domain. Replace them with the poets’ own approved URLs, or leave the fields blank.

## Edit the book

1. Open **anthology-editor.xlsx** in Google Sheets, Excel or LibreOffice. Each edition has a tab. Keep an ID with its poem even when you change the order or title. Put the author’s chosen credit in **author**. Keep all lines of a poem inside its single **poem** cell, including intentional empty lines between stanzas. The demo texts are original and the credits are fictional.
2. In Google Sheets, select the edition tab and use **File → Download → Comma-separated values (.csv)**. A quoted, multiline CSV cell keeps all the lines together. Save the result over **tide-table.csv** in your working copy.
3. Run the command below with Python 3.9 or newer. The converter produces a Twine source file with one contents passage and one stable passage per poem.

    python3 build.py tide-table.json tide-table.twee

4. In [Twine 2](https://twinery.org/), open **Library → Import** and choose **tide-table.twee**. Select **Tide Table** in the story library. Under **Build**, click **Publish to File** and save the HTML beside the workbook. The two bundled editions were published with Twine 2.12.1 and Harlowe 3.3.9.
5. Open the saved HTML. Rehearse both “Low water” links, use **Back to contents** after each, and check the poet credit and line breaks. Rowan Lark’s poem has a blank homepage cell and shows no homepage link.

## Publish another edition

*Night Windows* comes from the same converter with a different spreadsheet tab, roster and edition ID. It contains a second pair of identically titled poems. Run **python3 build.py night-windows.json night-windows.twee**, then import and publish it the same way.

For a new anthology, copy an edition JSON. Set the **title**, the matching CSV filename under **roster**, and a fresh **ifid**. Generate the ID with **python3 -c "import uuid; print(uuid.uuid4())"**. For a revision of the same book, keep its IFID and stable poem IDs. Back up any changes made in Twine before reimporting updated source. The spreadsheet is the master for this workflow.

The original converter, workbook and sample poems are available under the included MIT license. The Harlowe 3.3.9 runtime in the published HTML was created by Leon Arnott and is distributed under the zlib license. The compiled files retain the native publisher’s embedded runtime and component notices. [Harlowe project](https://twine2.neocities.org/) · [Source workflow described by a Harlowe editor](https://intfiction.org/t/excel-to-twine-is-it-possible-to-create-passages-automatically-from-an-exported-html-table/78071)
