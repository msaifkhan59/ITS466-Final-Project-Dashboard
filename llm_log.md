# LLM Log (Path A)

**Name:** Muhammad Saif Ullah  
**Course:** ITS 46600 – Data Visualization

## How I worked on the project

I started with the dashboard starter kit given by my professor. It already had the basic filters, KPI cards, weekly revenue chart, stacked column chart and data table. I used this as my starting point and worked on completing and improving the dashboard myself. The final dashboard also includes the subcategory margin bar chart, customer scatterplot, state map, customer segment filter and changes to the layout.

I used Claude AI to review my work and help with some smaller changes. I used it as a guest, so I no longer have the original chat history. I do not remember the exact prompts, dates or responses. The entry below is based on what I remember, and the later entries are reviews I can document from my current ChatGPT conversation.

## LLM interactions

| # | Date | LLM | What I wanted | Result | What I checked or learned |
|---|------|-----|---------------|--------|---------------------------|
| 1 | Earlier in the project (exact date unknown) | Claude (version unknown) | Review my existing work and help with smaller changes | I received some feedback and assistance with the dashboard. The exact changes are not remembered. | The original chat is no longer available, so I cannot reliably record the individual suggestions or fixes. |
| 2 | 12/16/2026 | ChatGPT | Review my project files against the assignment instructions | Identified several possible improvements in the code, README and LLM log. | The Python file passed a syntax check. The review found that the empty column selection was not handled in the code even though the README said it was. A full dashboard test was not done. |
| 3 | 12/16/2026 | ChatGPT | Compare my completed app with the professor's starter kit and review the workbook | Identified which dashboard components were provided and which were added or changed. The workbook was used to calculate the total revenue, profit, margin, number of orders and return rate. | The workbook contains 30,000 transactions. Total revenue is $14,014,268.21, profit is $5,259,597.76, and profit margin is about 37.5%. These are expected values to compare with the dashboard during testing. |
| 4 | 12/16/2026 | ChatGPT | Make small corrections to my existing app and README, keeping the code simple | Improved the file path, currency formatting, empty selections, weekly gaps, map join and filter labels. | Python syntax and data logic passed eight test cases using the course workbook. Streamlit and Plotly were not available for a live visual test. |
| 5 | 12/16/2026 | ChatGPT | Review my report and put the corrected project files together | Updated the technical notes and process discussion, checked the workbook comparisons and kept the existing screenshots clearly labeled as earlier-version evidence. | The five comparisons matched the workbook at the stated precision. Fresh screenshots and a live test are still needed. |
| 6 | 12/16/2026 | ChatGPT | Check the updated dashboard after I ran it on my laptop | Reviewed my live overview screenshot and confirmed that all four sales charts appeared and the five KPIs matched the workbook. | The dashboard opened successfully at localhost. The all-filter values were $14.01M, $5.26M, 37.5%, 30,000 and 5.4%. |
| 7 | 12/16/2026 | ChatGPT | Check whether the earlier screenshots from Claude can still be used | Reviewed the Customers, Data table and Overview images. Recommended keeping the earlier Customers and Data table images and replacing Overview. | The original images show the same normal functionality, but the captions differ from the revised version. They are identified as earlier-build evidence. |
| 8 | 12/16/2026 | ChatGPT | Check the empty-filter and empty-column screenshots from my updated app | Confirmed that removing all regions displayed the no-data warning and clearing all table columns displayed the column warning. | I ran both tests on my laptop and shared screenshots. The warnings appeared without a visible app error. |

## Findings from the final review

- The earlier weekly chart could show zero sales for an excluded year if two nonconsecutive years are selected.
- The README says the app handles an empty column selection, but that check was missing.
- The earlier dashboard caption said all filters updated everything. The customer scatterplot actually only responds to Region and Segment.
- The course starter kit uses a file path relative to app.py, which is more reliable than the current working-directory-relative path.

These are findings from the final review, not mistakes I can attribute to Claude. The code changes are now included in the revised application. The data logic was tested. I also ran the revised dashboard on my laptop and confirmed the overview and both empty-selection warnings.

The log has eight entries: one retrospective entry for my earlier use of Claude and seven documented ChatGPT review interactions. I cannot recover or count individual Claude prompts from the guest session.

## Reflection

For this project, I started with the starter kit provided in class instead of starting with an empty Python file. This gave me a basic dashboard that I could build on. My goal was to complete the dashboard and make sure the final result was simple enough for me to understand and explain.

I mainly used AI as an extra source of help after doing my own work. I used Claude to review the project and help with smaller changes. Since I no longer have my original chats, I cannot accurately describe where each suggestion was used or which suggestions were wrong. I should have saved the conversations or written notes while working on the project.

During the final review with ChatGPT, I found out that the code and the README did not match in a few places. For example, the README mentioned an empty column warning that was not actually in the program. The review also pointed out a problem with the weekly chart when a user selects years that are not next to each other. These are good examples of why looking at the code alone is not enough. The final data-logic tests checked different filter combinations. I also ran the updated dashboard on my laptop and confirmed that the overview and two empty-selection warnings worked.

If I did this project again, I would keep a short log from the beginning and record the changes after each review. I would also check the dashboard numbers against the Excel workbook and test each change before accepting it. This would make it easier to explain both my own work and the help I received.
