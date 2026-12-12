---
title: Sole Trader Allowable Expenses: Sort a Year of Spending With AI in an Afternoon
description: What counts as a sole trader allowable expense in the UK, and a free AI method to sort a year of bank lines into HMRC's categories in an afternoon.
date: 2026-11-17
tile: receipts-and-expenses
---
Sole trader allowable expenses are the business costs you can take off your income before tax, and every one you miss means paying tax on money you never kept. The hard part is rarely the rules. It is the hundreds of uncategorised bank lines. This guide explains what counts (with the official GOV.UK rules, checked 29 November 2026) and shows a free method that uses ChatGPT or Claude to do the first sort in an afternoon, while you stay in charge of the final answer.

*We are not financial advisers.* AI suggestions are a starting point, not tax advice. Check anything unclear with an accountant or the official guidance in your country.

## What counts as a sole trader allowable expense (UK)

GOV.UK's [expenses if you're self-employed](https://www.gov.uk/expenses-if-youre-self-employed) lists these groups of allowable costs:

- Office costs (stationery, phone bills)
- Travel costs (fuel, parking, train or bus fares)
- Clothing (uniforms)
- Staff costs (salaries, subcontractor costs)
- Things you buy to sell on (stock, raw materials)
- Financial costs (insurance, bank charges)
- Business premises costs (heating, lighting, business rates)
- Advertising or marketing (website costs)
- Subscriptions (trade or professional journals)
- Training courses related to your business

Three rules catch people out:

1. **Mixed use: claim the business part only.** GOV.UK's own example is a £200 phone bill where £70 is business use, so £70 is the expense.
2. **Entertaining clients usually doesn't count.** GOV.UK says you cannot usually claim for entertaining clients, suppliers or customers, including a working lunch. A staff event where employees are the main attendees is the exception. See [marketing, entertainment and subscriptions](https://www.gov.uk/expenses-if-youre-self-employed/marketing-entertainment-subscriptions).
3. **The £1,000 trading allowance replaces expenses.** If you use the tax-free trading allowance, you cannot also claim expenses. It usually only makes sense if your real costs are under £1,000. The same £1,000 also decides whether you have to register at all: see [do I need to register as self-employed](/guides/do-i-need-to-register-as-self-employed/).

### Simplified expenses: flat rates instead of receipts

For some costs you can use HMRC's [simplified expenses](https://www.gov.uk/simpler-income-tax-simplified-expenses) flat rates:

- **Vehicle mileage (2026 to 2027 tax year):** 55p a mile for cars and goods vehicles for the first 10,000 miles (it was 45p before 6 April 2026), then 25p; motorcycles 24p.
- **Working from home:** £10 a month for 25 to 50 hours, £18 for 51 to 100 hours, £26 for 101 hours or more. Phone and internet are not included in the flat rate.

Since 6 April 2024, cash basis (recording money when it actually comes in or goes out) has been the default for sole traders, which makes the bank export below a natural starting point.

## Use AI to sort your expenses: 7 steps

### 1. Export your transactions

Most business bank accounts and accounting tools let you download transactions as a CSV or Excel file. Pick one period, such as a tax year (6 April to 5 April in the UK). Keep the date, description, amount and reference columns. If business and personal spending share one account, this step grows every year; our guide on [whether sole traders need a business bank account](/guides/do-sole-traders-need-a-business-bank-account/) explains when to separate them.

### 2. Remove what the AI does not need to see

Delete or mask account numbers, card numbers and anything that identifies customers. Check your AI tool's data settings too: many plans let you turn off use of your data for model training. If you would not email the file to a stranger, clean it first.

### 3. Use HMRC's groups as your category list

A fixed list stops the AI inventing new categories each time. For a UK sole trader, match the groups above, plus two more:

- Office costs
- Travel and vehicle
- Clothing
- Staff and subcontractors
- Stock and materials
- Insurance and bank charges
- Premises
- Advertising and marketing
- Subscriptions
- Training
- Client entertainment (usually not allowable)
- Personal or unclear

Outside the UK, use the categories your accountant or accounting software uses.

### 4. Paste a clear prompt

Upload the file and paste:

*"You are helping a UK sole trader sort bank transactions. Add a column called Category, using only the categories in the list below. Add a column called Confidence with High, Medium or Low. If a transaction could be personal, or you cannot tell what it is, use 'Personal or unclear' and Low. Put meals with clients under 'Client entertainment'. Do not change any dates or amounts. Return the result as a downloadable spreadsheet."*

Then paste your category list and any rules, such as "Anything from [supplier] is Stock and materials".

### 5. Review the Low and Medium lines yourself

Sort by Confidence. Fix every Low and Medium line, then spot-check some High ones. For mixed-use costs like your phone, write down the business share and how you worked it out. If the same mistake appears twice, add a rule and run it again.

### 6. Check the totals

Ask the AI to total each category, then compare the grand total with your bank export. They should match exactly. If they do not, a line was dropped or changed, so do not use that file.

### 7. Save the prompt for next time

Keep the prompt, list and rules in a document, a Claude Project or a custom GPT. Next month the sort takes minutes. Want to see how much time this kind of job costs you each month? Try the [free admin time calculator](https://understandaiwithme.com/tools/admin-time-calculator/).

## Keep the receipts as well

A categorised bank list does not replace receipts and invoices. If you never kept them, [no receipts for your Self Assessment?](/guides/no-receipts-self-assessment/) explains what GOV.UK allows and how to label estimated figures. Our guide to [ending the month-end receipt hunt](/guides/end-the-month-end-receipt-hunt/) sets up a simple capture habit. Record-keeping rules:

- **UK:** keep records for at least 5 years after the 31 January submission deadline of the relevant tax year. See [GOV.UK: how long to keep your records](https://www.gov.uk/self-employed-records/how-long-to-keep-your-records).
- **Australia:** the ATO says to keep most business records for 5 years. See the [ATO record-keeping overview](https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/record-keeping-for-business/overview-of-record-keeping-rules-for-business).
- **US:** it depends on your situation. See the [IRS recordkeeping guidance](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping).

Elsewhere, check your local tax authority.

Once your totals are ready, [your first Self Assessment as a sole trader](/guides/first-self-assessment-as-a-sole-trader/) shows which boxes they go in and gives a free AI check to run before you submit.

## When to hand it to an accountant

If your list has lots of "Personal or unclear" lines, you bought equipment, or you are unsure about mixed use, a second pair of eyes is worth it before 31 January. Our [5-minute check: do I need an accountant as a sole trader?](/guides/do-i-need-an-accountant-as-a-sole-trader/) helps you decide, and [how to choose an accountant for a small business](/guides/how-to-choose-an-accountant-for-a-small-business/) lists the questions to ask before you sign. If you want a fixed monthly fee, [Caroola Accountancy](/go/caroola) is the UK online accountant we recommend for sole traders (affiliate link: we may earn a commission at no extra cost to you). More options are on our [receipts and expenses](/fix/receipts-and-expenses/) page.

## FAQ

### What expenses can a sole trader claim?

In the UK, costs that are only for your business: office costs, travel, uniforms, staff, stock, insurance and bank charges, premises, marketing, subscriptions and training. For mixed-use items, claim the business share only. Client entertainment usually does not count.

### Can I claim expenses and the £1,000 trading allowance?

No. GOV.UK says you cannot claim expenses if you use the £1,000 trading allowance. Compare your real costs with £1,000 and use whichever helps you more.

### Is it safe to let AI decide what is tax-deductible?

Use AI to sort, not to rule. It cannot know why you bought something, and a restaurant bill could be personal or entertainment. Review every Low and Medium line and ask an accountant about anything unclear.

## The short version

- Allowable expenses are business-only costs in HMRC's groups; claim only the business share of mixed-use items, and client entertainment usually doesn't count.
- The £1,000 trading allowance and expenses can't be combined; flat rates (55p a mile for 2026 to 2027) can replace receipts for some costs.
- Export a year of transactions, clean them, and have AI sort them into a fixed category list with a Confidence column.
- Review the Low and Medium lines, make sure totals match, save the prompt and keep your receipts.
- We are not financial advisers: check anything unclear with an accountant.
