# Simple Sales Management App

## Overview

This is a simple sales management app for small sales teams, made with Python and CSV.
Sales staff and sales assistants can register, check, and summarize raw sales records: who sold what, at what price, how many, and when.
The app's screens and messages are in Japanese, because it is made for sales teams in Japan.

## Purpose

I made this app as the next step after my first app, a simple inventory management app (register, display, search, change, and delete).
The goal was to gain experience with business data: breaking the program into functions, calculating, searching, and summarizing.
In my first app, I left most of the coding to AI. This time, I focused on writing the code myself.
In the future, I aim to build apps that use my bookkeeping knowledge and to manage data with SQL.

## Main Features

- **Register Sale**: Enter the sales staff ID, product name, unit price, quantity, and sale date. The sales amount is calculated automatically by multiplying the unit price by the quantity.
- **List Sales**: Shows registered sales, five at a time.
- **Search Sales**: You can search in three ways: by sale ID (exact match), by product name (partial match), or by sales staff ID.
- **Edit Sale**: Change one of these items: product name, unit price, quantity, sale date, or sales staff ID. When you change the unit price or quantity, the sales amount is calculated again.
- **Delete Sale**: Shows the sale and deletes it after you confirm.
- **View Sales Summary**: Shows the number of sales, the quantity sold, and the sales amount, in total and for each sales staff member.

## Technologies and Environment

| Item | Details |
|---|---|
| Language | Python 3.14 (requires 3.12 or later) |
| Data management | CSV |
| Development environment | Visual Studio Code |
| Other | Developed on Windows, Git and GitHub |

The app is built mainly with functions (def). It does not use SQL or object-oriented programming.

## How to Use

### 1. Start the App

Run `sales_app.py` to show the menu.
If `sales.csv` does not exist, it is created automatically. To try the app with sample data, copy `sample_sales.csv` and rename the copy to `sales.csv`.

![Menu screen](images/menu.png)

The screen is in Japanese. The menu items mean:

```text
1. 売上登録 (Register Sale)
2. 売上一覧 (List Sales)
3. 売上検索 (Search Sales)
4. 売上変更 (Edit Sale)
5. 売上削除 (Delete Sale)
6. 売上集計 (View Sales Summary)
0. 終了 (Exit)
```

### 2. Use Each Feature

- **Register Sale**: Follow the instructions on the screen and enter the sales staff ID (e.g., A001), product name, unit price, quantity, and sale date (e.g., 2026-10-16).
- **List Sales**: After every five sales, the app asks 「続きを表示しますか？(y/n)」 ("Show more? (y/n)"). Enter y to see the next five.

![Sales list (stopped after five sales)](images/list.png)

- **Search Sales**: Choose the search type with a number from 1 to 3, then enter the sale ID, product name, or sales staff ID. You can search with only part of a product name.

![Search results for 「ペン」 (pen)](images/search.png)

- **Edit Sale**: Enter the sale ID. When the sale is shown, choose the number of the item you want to change.
- **Delete Sale**: Enter the sale ID, check the sale shown, and choose 「1.はい」 (1. Yes).
- **View Sales Summary**: Shows the overall totals and the totals for each sales staff member.

![Sales summary](images/total.png)

### 3. Exit the App

Enter `0` to exit.

## File Structure

```text
sales-app-v1/
├─ sales_app.py
├─ sample_sales.csv
├─ images/
├─ README.md
└─ README_en.md
```

- `sales_app.py`: The main Python code of the app
- `sample_sales.csv`: Sample data for testing (30 records)
- `images/`: Screenshots used in the README
- `README.md`: Description of the app (Japanese)
- `README_en.md`: Description of the app (English)

`sales.csv` (sales data) and `last_id.txt` (the last sale ID used) are created automatically when you run the app.

## Data Fields

Sales data is stored in seven CSV columns.

| Column | Description |
|---|---|
| sale_id | Sale ID |
| staff_id | Sales staff ID (e.g., A001) |
| product_name | Product name |
| unit_price | Unit price |
| quantity | Quantity |
| sales_amount | Sales amount (unit price × quantity, calculated automatically) |
| sale_date | Sale date (YYYY-MM-DD) |

## Development Process

- I worked in this order: specification → design document → WBS (16 tasks) → coding → end-to-end test.
- I coded one function at a time with these steps: (1) check the specification and design document, (2) write "what to do" in Japanese, (3) turn it into code, (4) explain by myself what each variable holds (including its type) and how the process flows.
- Step by step, I learned to write the "what to do" notes by myself: first by building on earlier functions, and then from the specification only.
- I kept a development diary, a WBS, and a weekly timetable every day.
- When I got stuck, I followed a rule: after 15 minutes, I got a hint with the line number, and after another 15 minutes, a stronger hint.

**Scale and Time**
The app has 25 functions and a menu with six features plus Exit. The design had 15 functions, but I added parts for display and input checks, so the final version has 25. From fixing the specification (October 1, 2026) to finishing the app (December 4), I spent about 133 hours on study and development (the original plan was 45.5 hours).

## Testing

- I made a checklist for the end-to-end test and checked all 32 items for menus 0 to 6 in three situations: normal use, input mistakes, and no data. All the expected tests passed. The purpose was to make sure that the app does not stop and shows the correct message, not only in normal use but also when the user types something wrong or when there is no data.
- In the checklist, I wrote "what to type" and "what should appear to pass" in exact words. This was to compare the results with the specification and check that the app works as expected. I also checked that the app asks for the input again after an input mistake.
- The input checks run in order from the top, so I chose test values that pass the earlier checks. For example, to test "Is the first letter A?", I entered "B001" (four characters), not "B" (one character). With one character, the "four characters?" check stops it, and the test never reaches the check I wanted to test.
- I decided the data before the test, made the expected results, and then compared them with the actual results. When I calculated the expected results, I included the changes made by earlier tests (register, edit, and delete).
- In the end-to-end test, I found a bug: a new sale got ID 32 instead of 31. The cause was that the sale ID went up even when registration was stopped in the middle (I confirmed this by stopping it with Ctrl+C). I fixed it by moving the step that decides the sale ID to after all items are entered, and the test passed when I ran it again.
- For the "five at a time" list, I made a checklist of seven items in the form "what to type → what should appear to pass." I thought of the test items myself and wrote them down. I tried them by actually typing, and all the expected test cases passed.

## Design Points and Decisions

- **How sale IDs are decided**: A new sale ID is the "last used number" saved in `last_id.txt`, plus one. If the app used the largest number in the CSV plus one, then after ID 30 was deleted, the number 30 would come back, and the deleted sale and the new sale would have the same number.
- **Automatic calculation of the sales amount**: The sales amount is calculated automatically by multiplying the unit price by the quantity. When you change the unit price or quantity, the sales amount is calculated again, so it is always correct.
- **Reusable input checks**: I put the input checks for numbers and dates into shared functions and reused them. I did not have to write the same code many times, and when I want to change a check, I only need to fix one place.
- **Reading and writing the CSV**: Every feature reads the CSV again at the start, so it always works with the latest data. When editing or deleting, the app writes all the data back to the CSV. Changing only one line in the middle of a file is difficult, and rewriting the whole file keeps the other data safe.
- **Search methods**: Each sale ID is a different number, so sale IDs are searched by exact match. Product names are searched by partial match, so you can find them by typing only part of the name, even if you do not remember it exactly (for example, 「ボールペン」 finds both the black and red pens). Sales staff IDs are changed to uppercase before searching, so you can also type them in lowercase.
- **Five at a time in the list**: The list shows sales five at a time. Even when the number of sales can be divided by five, the app does not ask "Show more?" after the last page. There is nothing more to show, and this way the user knows it is the end. You can also stop the list when you find the sale you are looking for.
- **Keeping columns aligned with Japanese text**: In the list and summary tables, the columns stay aligned even when Japanese characters (full-width) and English letters or numbers (half-width) are mixed. I made helper functions that count a full-width character as width 2 and a half-width character as width 1, and add spaces until each item reaches its set width. If characters are simply counted, lines with more Japanese text become misaligned and hard to read.
- **Summary by sales staff**: I made a small dictionary for each staff member and added up the number of sales, the quantity, and the amount in it. This keeps the three numbers together for each staff member. Staff members are listed in order of staff ID. This app does not use a ranking by sales amount. It only shows raw sales records (who sold what, at what price), and leaves evaluation to the user.
- **No "five at a time" in the summary**: Five at a time is useful in the list because there are 30 sales. However, this app is for small sales teams, so there are only a few staff members (three in the sample data). There are fewer than five, so I did not add it to the summary and used the time to finish the list feature instead.
- **Matching the on-screen text**: I checked the text on the screen against the specification and design document one character at a time, and fixed 11 places. This was not only for a consistent look, but also to make it easy to judge in tests whether a result passes or not.

## What I Learned

- The direction of values passed to a function (`input_positive_int`): The caller passes a value to the function, and the function returns the processed result to the caller. When a function is used as a shared part, I need to pay attention to the types of the values it receives and returns.
- Values read from a CSV file are strings (str), so I need to convert them to int before calculating.
- `return` is used not only to return a value, but also to end a function early and break up the flow of the process.
- How to summarize data by making a dictionary for each staff member inside a larger dictionary (a dictionary in a dictionary, `total_sales`).
- The structure of code blocks (`sales_list`): Lines before the for loop run only once, lines inside the for loop run once for each record, and lines inside the if statement run only when the condition is true. Where a line is placed changes how many times it runs.
- `!=` is used when two values are not equal, and `and` is used when the conditions on both sides are true.
- Reading and writing a text file (`new_sale_id`): When writing, I convert the value to a string with `str()` and then write it with `f.write()`. When reading, I convert the value to a number with `int()`. I also learned how to find the largest value with a for loop.
- It is a good idea to think about the amount of data (how many staff members and how many sales) when deciding the specification.
- How to revise a plan: I treated the overall goal as temporary, and recorded the gaps from the plan, the knowledge I lacked, and the support I got from AI in my development diary and other records. The work took several times longer than planned (because my skills were not yet solid and my estimates were too optimistic), but based on my records, I revised the estimated total time from 85 hours to 160 hours.

## Challenges

- In my first app, I left almost all of the coding to AI, so my coding skills were not enough. It took a long time to study and make up for this weakness (about 20 hours, while I had planned 6 hours). In the design stage as well, I had to check more things because of my limited coding knowledge, and it took longer.
- When values were passed between functions, it was hard to understand where they were str and where they were int. I felt that when using functions, I need to understand the overall purpose; otherwise, I lose track of how the caller and the function are connected.
- I was busy for personal reasons at times, but I kept my weekly study time without slowing down my pace much.
- With the help of AI, I can now picture the design, but I still do not fully understand where to place the indentation of for loops and the if statements inside them. I think I can understand it better by thinking about the role of each line in the whole program, and I plan to check this in a full review of the code.

## Future Improvements and Limitations

These improvements will not be made to this app. I plan to use them in my next app.

- **No way to cancel in the middle**: There is no way to cancel registering or editing in the middle. For now, the only way is to stop the whole app with Ctrl+C. I did not think of this at the design stage because of my lack of experience. I want to keep learning and make apps that are easier to use.
- **Capital Y**: In the list, if you enter a capital "Y" for "Show more? (y/n)", the next page is not shown. I should have changed the input to all uppercase or all lowercase letters before comparing it, and made the question match.
- **Style rules**: The style of the messages is not consistent: some end with "。" and some do not. (Before publishing, I changed the numbering style in the edit menu to "1. " to match the other menus.) I should have made rules for the wording and a list of on-screen messages when deciding the specification, and checked each feature against them.
- **Summary by period**: The app cannot summarize sales for a set period (monthly, quarterly, and so on). I thought about it at the design stage, but I left it out on purpose to keep the scope of this simple version and to shorten the development time. In the future, I want to make summaries that meet users' needs, such as monthly and quarterly summaries.
- **Managing data with CSV**: At first, I planned to manage the data with CSV only. As I developed the app, I learned that SQL is necessary when the data grows or when several people use the app. I plan to learn SQL when the time is right and make apps that are easier to use.
- **No automated tests**: I test the app by typing by hand. When I have the chance, I would like to write automated tests so that I can test the app easily.

## How I Used AI

In this project, I used ChatGPT and Claude as partners for discussion, and for some tasks I relied on AI for more than half of the work. The table below shows how the work was shared.

| Task | Who did what |
|---|---|
| Requirements and specification | I discussed them with AI, and I decided what to build and what to leave out. |
| Design document and checklists | AI suggested the format, and I wrote the contents. |
| Code | I wrote it myself. When I got stuck, I used hints from AI, and some parts were done in a fill-in-the-blank style. |
| Running tests and checking bugs | I did this myself. I confirmed the causes of bugs through my own experiments. |
| Development diary and README | AI drafted the diary, and I checked it. For the README, AI organized the structure and text, and I checked and corrected it. The design points, testing, what I learned, and future improvements are based on my own bullet points, which AI turned into sentences. |
| English README | AI translated it, and I checked the meaning. As English practice, I also filled in key words in some sentences. |

In my first app, I left most of the coding to AI. This time, I set rules such as "do not show the answer for the parts I need to think about" and "get a hint after 15 minutes of being stuck," and I focused on writing the code myself. I plan to review the parts I still do not fully understand (such as passing values between functions and the structure of code blocks).
