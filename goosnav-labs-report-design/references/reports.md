# Report layout

Use the [reviewed ShareLaTeX project](https://github.com/goosnav/goosnav-brain/blob/a034e38eb5e20fe4c6ed35192b101a986793877f/01-BRANDING/01.04-TEMPLATES/Goosnav-Labs-Report.zip) and [PDF proof](https://github.com/goosnav/goosnav-brain/blob/a034e38eb5e20fe4c6ed35192b101a986793877f/01-BRANDING/01.04-TEMPLATES/Goosnav-Labs-Report.pdf) when available. The older R4 JSON and ReportLab workflow applies to historical releases. The proof's five pages illustrate one subject. Let the evidence determine length.

## Set the document fields once

Edit `main.tex`. Use `labs-report.sty` for typography and the supplied `chimera.pdf` for the mark. Keep US Letter paper, black on white and Times New Roman throughout, including captions, running fields and diagrams. Read the font instructions in the project's README. Confirm the embedded faces in the export.

- **Title sheet.** Use `cover.tex`. Start the block one inch from the top and sides. Each of five rows is 50 PDF points high. Use a 16 pt label band, 8 pt centered labels, 7% black behind labels only and 0.9 pt rules. The logo cell at upper left spans two rows. Leave its top and left open.
- **Fields.** Place `DocumentID` and `Revision` above `ReportStatus` and the generated page count on the right. Give `ReportTitle` the entire third row, regular 20 pt or two lines of 15 pt. Pair `DocType` with `IssueDate` on row four. Pair `AuthorTeam` with `Department` on row five. Use a month name, day and year.
- **Notice.** Set `Handling`, `Restrictions` and `CopyrightNotice` near the foot outside the block. Keep the short label consistent on later pages. The separate fillable cover does not update TeX fields.
- **Running fields.** After the title sheet, put the small mark at upper left. Set type and date on separate lines at upper right above a fine rule. Place ID and revision at bottom left, handling in the center and current and total pages at right. Count the title sheet.

## Make the evidence easy to check

Start `contents.tex` on page two. Generate contents, figures and tables from headings and captions. Keep identifiers flush left, titles inset 60 pt and page numbers flush right. Test entry and page links. Use title case for headings and as few levels as the argument needs.

Start the article on a fresh page. Center the regular 17.5 pt title over a short inset `ReportAbstract`. Answer four questions. What did the review ask? What did it examine? What did it find? What decision follows?

Use one continuous pair of columns below the abstract. Set body text at 10 pt with 11.45 pt line spacing and a 19 pt column gap. Indent paragraphs. Keep headings with their text. Check column breaks after every revision. Let an exhibit span both columns only if a single column would make it unreadable.

- Put a centered title above each table. Use Roman numerals, 9 pt type, a complete 0.9 pt grid, 4 pt horizontal padding, a 10% gray header and white data rows. Center values on both axes. Put units in the column headings.
- Place a centered caption below each figure. Use capital letters and 9 pt type. Outline bars and distinguish series with a rising diagonal, crossed diagonals or square grid. Use distinct markers and dashed limits on plots. Reference exhibits by generated labels.
- Keep only relevant exhibit files. Replace linked data in charts and appendices together. Remove obsolete example references, forced breaks and unused files. Check the argument when values change.

End the paper in its column with the result, decision, owner and conditions for reconsideration. Put needed appendices on a fresh full-width page. A reader should be able to reproduce a key result from those records or its cited source.
