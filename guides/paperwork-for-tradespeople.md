---
title: How to Cut Paperwork for Tradespeople: One Voice Note, Three Jobs Done (Free AI)
description: Cut paperwork for tradespeople with free AI: one voice note in the van becomes a job log line, invoice lines and a customer message. No coding.
date: 2026-12-14
tile: build-ai-automation
video: 0-HzgtujT9o
video_live: 2026-12-17T19:00:00Z
---
The job itself is fine. It's what comes after: eight at night, kitchen table, three jobs to write up, two invoices to send and a customer waiting to hear what you found. One electrician on a trade forum summed it up: "I'm running myself into the ground with paperwork!" This guide shows a free way to cut **paperwork for tradespeople**: one voice note recorded in the van becomes a job log line, invoice lines and a customer message, using free ChatGPT and a free Google Sheet. No new app, no coding, and you check everything before it goes anywhere.

It's built around an electrician, but it works the same for plumbers, heating engineers, builders, cleaners and any other trade, in any country.

## The fair objection first

Plenty of tradespeople say setting up software is never as simple as the videos make it look. That's fair. Job management apps can be great, but they can also be one more thing to learn and pay for. So this system is deliberately small: one prompt and one sheet. Try it for a week. If it doesn't save you time, stop.

## Step 1: Find your worst paperwork job

Don't try to fix "admin". Fix one job.

1. Open the free [admin time calculator](https://understandaiwithme.com/tools/admin-time-calculator/).
2. Type in how long each paperwork job takes you in a normal week: write-ups, invoices, quotes, chasing payments, customer messages. Use your own numbers, not guesses from the internet.
3. Start with whichever job comes out biggest.

For a lot of trades, it's the write-up after each job: what you did, what you used, and what to tell the customer. That's the one this guide fixes. If your biggest job is something else, our [one-week admin time audit](/guides/use-ai-to-find-where-your-admin-time-goes/) helps you pin it down, and there are matching guides for [chasing unpaid invoices](/guides/automate-invoice-reminders/) and [catching missed enquiries](/guides/job-enquiry-form-for-electricians/).

## Step 2: Record one voice note in the van

Catch the job before you forget it.

1. Straight after the job, still in the van, open your phone's notes app.
2. Tap the microphone on the keyboard (voice typing) and talk for about 40 seconds.
3. Say what you did, the parts you used, the time on site, any certificate number, and anything you'd quote for next time.

One rule: no full names or addresses in the note. A job number and the town are enough. The customer's details stay in your invoicing app, not in an AI chat.

## Step 3: Turn the note into three pieces of paperwork with one prompt

Paste your note into free ChatGPT (or Claude, or Gemini) with this prompt. Change the trade and the country to yours.

**Prompt:** *I'm a self-employed electrician in the UK. I'm not VAT registered. Never add VAT. From the job note below, write three things. One: a single line for my job log, with date, job number, town, work done, parts, hours and certificate number, separated by tabs. Two: invoice line items using only the prices I give you. Three: a short, friendly message to the customer saying what I did and any advice. Only use facts from my note. If something is missing, write [CHECK] instead of guessing.*

Then paste the note underneath, with your prices for labour and parts.

### Watch for this mistake: AI adding VAT

Without that line, free AI can add VAT at 20% to the invoice of a business that isn't VAT registered: it doesn't know your status unless you tell it. In the UK, GOV.UK is clear that you must register for VAT to start charging it ([VAT for businesses](https://www.gov.uk/vat-businesses)). So keep "I'm not VAT registered. Never add VAT." in the prompt unless you are registered. Elsewhere it's GST in Australia and sales tax in the US, with different rules, so check your local tax authority and tell the AI what applies to you.

The wider lesson: AI drafts fast, but it fills gaps with confident guesses. Read every invoice line and every number before anything goes to a customer.

### Drop the log line into a Google Sheet

1. Create a free Google Sheet with these headers in row 1: Date, Job no., Town, Work done, Parts, Hours, Certificate no.
2. Copy the job log line from the AI's answer.
3. Click the first empty cell in the Date column and paste. Because the line is separated by tabs, each part lands in its own column.

Now you have a searchable record of every job. When a customer rings back in six months, you find the job in seconds. And when your tax return is due, it doubles as a list of the work you did and were paid for (more on that below).

## Step 4: Save the prompt as a two-tap shortcut (the step most people miss)

Nobody retypes a long prompt in a van. Save it as a keyboard shortcut so it's always there.

1. **iPhone:** go to Settings, General, Keyboard, Text Replacement (or touch and hold the globe or emoji key while typing, then Keyboard Settings, Text Replacement). Tap +, paste the whole prompt as the phrase, and type a short code such as "jjob" as the shortcut.
2. **Android with Gboard:** open Gboard settings, then Dictionary, Personal dictionary, choose your language and tap +. Paste the prompt as the word and add "jjob" as the shortcut.
3. Test it: type "jjob" in any app and the whole prompt should appear. Paste your voice note under it.

Menu names can differ slightly between phone models and versions. If your phone won't take a prompt this long, pin it as the first note in your notes app instead and copy it from there.

## Paperwork for tradespeople at tax time

If you're a UK sole trader, your first or next Self Assessment return for the 2025 to 2026 tax year is due online by 31 January 2027. A job log doesn't replace your bank statements, invoices and receipts, but it makes matching payments to jobs much quicker. When you sort the year's spending, [sole trader allowable expenses](/guides/use-ai-to-categorize-business-expenses/) shows what you can claim, including the right mileage rate for this return. Our step-by-step guide to [your first Self Assessment as a sole trader](/guides/first-self-assessment-as-a-sole-trader/) and the week-by-week [Self Assessment countdown](/self-assessment-countdown/) show what to do and when. We are not financial advisers: check the rules for your situation with GOV.UK or an accountant.

## When it's worth getting this built for you

The free version needs a copy and a paste. If you'd rather it ran by itself (voice note in, invoice draft and log row out, linked to your invoicing app), that's a small automation someone can build. Our [DIY or hire someone to automate admin](/guides/hire-someone-to-automate-admin/) test helps you decide if the hours justify it: if the calculator shows this job costs you an hour or two a week or less, the free version is probably enough.

If it is worth it, describe the job on our [get an AI automation built](/fix/build-ai-automation/) page. It goes to [Digital One Agency](/go/digital-one), the build team we work with (affiliate link: we may earn a referral fee at no extra cost to you). We don't publish prices: every build is quoted on the task.

## FAQ

### How can I reduce paperwork as a self-employed tradesperson?

Time your paperwork for a week, pick the single biggest job and fix only that one. For most trades that's the write-up after each job: talk it into a voice note, let free AI turn it into a log line, invoice lines and a customer message, and check it before it goes.

### Do I need job management software as a sole trader?

Not always. If you're on your own and your main pain is write-ups and invoices, a prompt and a free Google Sheet may be enough. Software starts to earn its cost when you have staff, lots of jobs a week or need scheduling, certificates and payments in one place. Try the free route for a week first.

### Is it safe to put customer details into ChatGPT?

Keep personal details out. Use a job number and the town, not names, phone numbers or addresses, and keep customer records in your invoicing app. In the UK, the ICO's guidance applies to how you handle customer data; elsewhere, check your local data protection regulator.

## The short version

- Use the free admin time calculator to find your single worst paperwork job.
- Talk the job into a 40-second voice note in the van. No names or addresses.
- One prompt turns it into a job log line, invoice lines and a customer message.
- Add "I'm not VAT registered. Never add VAT." if that's you, and check every number.
- Paste the tab-separated line into a Google Sheet: instant job log, handy at tax time.
- Save the prompt as a keyboard shortcut so it takes two taps, not a paragraph.
- Rather it ran by itself? Run the DIY-or-hire test, then describe the job on our build page.
