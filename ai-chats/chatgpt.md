# Company Search Plan

30/12/2026, 11:31:58 pm  
<https://chatgpt.com/c/6b313c41-207c-83ee-ad4f-212e9f65ad3a>

---

> # Company search
>
>
> Thank you for applying to FileSure. This is your take-home project: one task, about 3 hours.
>
>
> FileSure (filesure.in) holds the official records of every Indian company and LLP: master data, directors, financials, filings and the original MCA documents. A small team builds it with the best AI tools available.
>
>
> **Use AI. We expect it.** Claude, ChatGPT, Cursor, Copilot, anything you like. We are not testing whether you can work without AI. We are testing how well you work with it: how you prompt it, how you check it, and what you make with it.
>
>
> There is one task. It takes about 3 hours. Send everything from the [Send your work](https://careers.filesure.in/project/send) tab by **Wednesday, 30 December at 11:59 pm India time**.
>
>
> ## The task: build a company search
>
>
> People rarely type a company’s name the way it’s registered. Build a search page over our list of 600 made-up companies that finds the right one anyway. It should:
>
>
> - Find companies by name, old name or company number, even with a spelling mistake
> - Show enough to tell two similar companies apart
> - Filter by state and status
> - Make it clear when nothing matches, and what to try next
>
>
> [**Download the company list (CSV)**](https://careers.filesure.in/public/data/companies.csv)
>
>
>
>
>
> Then put the page online on any free host (GitHub Pages, Vercel, Netlify, …).
>
>
>
>
>
> **How we assess the project.** AI steering 35 points, system architecture 20, functionality 20, presentation 15 and design 10. We use automated checks and AI to assess submissions and rank qualified projects for interview slots. Design it as if it were going live on filesure.in tomorrow, for CAs, lawyers and business owners. We will judge:
>
>
> - How clear and pleasant it is to use, the first time, with no instructions
> - Layout, typography, spacing and colour
> - How it looks and works on a phone as well as on a laptop
> - What it shows when the input is empty, wrong, or very long
>
>
> ## What to send
>
>
> 1. **Live link to the page.** It must open for anyone, without signing in.
> 2. **Code repository.** A public GitHub link, with all your code pushed.
> 3. **Your full AI chats.** Every conversation you had with AI for this task, unedited. We read them to see how you prompt. For Claude.ai or ChatGPT, share links to the chats, **and also save each chat as a Markdown file (.md)** in a folder named **ai-chats** in your repository. Use a chat-export browser extension: it saves the whole chat as Markdown in one click. We need Markdown, not PDF or screenshots. Open the file and check it shows your own messages in full. Don’t ask the AI to write out the chat for you: that is a rewrite, not the chat. We can’t always open share links, and a chat we can’t read counts as not sent. For Claude Code, Cursor or another editor, export the chat history into that same folder.
> 4. **A video where you show us your project,** as you would in a live interview. About 5 minutes, 10 at most. How to make it is just below.
>
>
> **Without the AI chats and the video, the project is not reviewed.**
>
>
> ## The video: show us your project, as you would in a live interview
>
>
> Imagine we are sitting across from you and we say, “Show us what you built.” Share your screen, turn your camera on, and talk us through it. About 5 minutes is enough, 10 at most.
>
>
>
>
>
> We’d like to hear the story of your project:
>
>
> - **What you built.** Open the page and use it, the way a customer would.
> - **How the parts connect.** Trace one example from input to result. What could go wrong and how would you check it? You can use AI throughout. You don’t need to write or explain individual lines of code.
> - **The decisions you made.** What did you choose, and why? What did you decide against?
> - **How you steered the AI.** What did you ask for, and where did you have to change its direction?
> - **What the AI got wrong.** Show us a real example.
> - **How you fixed it.** How did you notice, and what did you do?
>
>
> **Talk to us, don’t read to us.** In an interview you wouldn’t read your answers from a page, so please don’t do it here, and don’t ask AI to write a script. A few points on paper are fine. So are pauses, small mistakes and simple English. You built this, so nobody can explain it better than you.
>
>
> **If you read from a script, we can’t take your project forward, because we can’t tell what you understand.**

Alright. This is a genuinely interesting take-home assignment, and I think we should approach it as a **real product that could ship on FileSure**, not just a college-level search page.

There are five things we need to get right:

1. **Search quality:** Exact matches, partial matches, spelling mistakes, old company names and CIN/LLPIN searches.
2. **Information architecture:** Results should make similar companies distinguishable through company number, state, incorporation date, status and other relevant information.
3. **User experience:** Helpful empty states, typo suggestions, no-result recovery and sensible handling of unusually long queries.
4. **Visual design:** Professional, trustworthy interface for CAs, lawyers and business owners, responsive across desktop and mobile.
5. **AI steering:** Demonstrate thoughtful prompting, verification, iteration and correction. This carries 35% of the assessment.

### My proposed approach

| Phase | Work | Time |
| --- | --- | --- |
| 1 | Inspect CSV and understand data | 20 min |
| 2 | Design search architecture | 25 min |
| 3 | Build search and filtering | 50 min |
| 4 | Build polished responsive UI | 45 min |
| 5 | Test edge cases and refine | 25 min |
| 6 | Deploy and prepare submission | 15 min |
|  | **Total** | **180 min** |

### A few important decisions

- Use fuzzy search with sensible ranking rather than basic substring matching.
- Prioritise exact company numbers and exact names over approximate matches.
- Search both current and previous company names.
- Make filters work together with search.
- Avoid unnecessary backend infrastructure. A client-side solution is sufficient for 600 records.
- Give the interface a distinctive FileSure identity rather than making another generic dashboard.

### How we'll handle the AI assessment

I particularly want us to document genuine iterations:

- Initial architecture and implementation prompts.
- AI-generated mistakes and how we identified them.
- Changes we requested and why.
- Actual testing results.
- Final architectural decisions.

**One important thing:** They explicitly require unedited AI conversation exports. We must preserve the actual conversations ourselves, not reconstruct them afterwards.

---

### Let's get started.

My recommendation is **React + Vite + Tailwind CSS**, with a lightweight fuzzy-search implementation and CSV-based data loading.

First, let's inspect the actual 600-company dataset. The data should drive our search architecture and UI decisions, not the other way around.

I'll help you build this step by step, challenge questionable decisions, test the implementation and prepare you to confidently explain every part in the video.

The objective isn't merely to get a working link. It's to make the reviewers feel that this is a product they could actually put in front of their customers.

> is it an sde project or ai ml project

This is primarily an **SDE (Software Development Engineering) project**, with a strong product engineering component.

It is not an AI/ML project in the conventional sense.

### Why?

| Component | What you're demonstrating |
| --- | --- |
| Frontend | React, responsive UI, component architecture |
| Backend / Data | CSV processing, data handling, search architecture |
| Search | Fuzzy matching, ranking, relevance optimisation |
| Functionality | Filters, sorting, empty states, error handling |
| System design | Data flow, scalability, performance |
| Product thinking | UX decisions, user needs, information hierarchy |

### Where does AI fit in?

AI is primarily your development assistant, not necessarily a feature of the product.

FileSure explicitly says they want to evaluate:

- How you prompt AI.
- How you validate AI-generated code.
- How you identify hallucinations and mistakes.
- How you iterate and steer AI towards a better solution.

### My recommendation

Approach this as a **Frontend/Product Engineering project with search and data engineering elements**.

Don't unnecessarily introduce:

- LLM APIs
- RAG pipelines
- Embeddings
- Vector databases
- Machine learning models

For 600 company records, a well-designed fuzzy search algorithm will probably be more effective, faster and easier to explain.

**One interesting distinction:** The assignment is testing your ability to build software *using AI*, not your ability to build software *powered by AI*.

That's an important distinction to understand before starting.

> but i know aiml not sde or any language or framewrofks

Then I want you to look at this assignment a little differently. Don't panic or reject the opportunity just because it looks like an SDE project.

**You can absolutely attempt this, even if your strongest background is AI/ML rather than conventional software development.**

In fact, FileSure explicitly says:

> We are not testing whether you can work without AI. We are testing how well you work with it.

That changes the nature of the assignment considerably.

### 1. What you actually need to know

You don't need to become a React developer in three hours.

You need to understand a few concepts:

| Concept | What you need to understand |
| --- | --- |
| HTML | Structure of a webpage |
| CSS / Tailwind | How the page looks |
| JavaScript | How interactions and search work |
| React | How UI components are organised |
| Fuzzy search | How to find names despite spelling mistakes |
| GitHub | How to publish your code |
| Vercel | How to deploy your website |

We can learn these concepts while building the project.

### 2. How I'd approach it with your background

You already know Python, ML algorithms, data preprocessing, feature engineering and evaluation.

There are transferable concepts here:

- **Fuzzy search:** Similar to approximate matching and similarity metrics.
- **Search ranking:** Similar to scoring and ranking predictions.
- **Data cleaning:** Similar to your ML preprocessing pipelines.
- **Testing:** Similar to evaluating model performance against edge cases.
- **System architecture:** Understanding how data flows through different components.

You aren't starting from zero. You're entering an unfamiliar application-development environment.

### 3. Technology stack I'd recommend

I'd actually simplify my earlier recommendation.

| 💻 **React + Vite** | Recommended |
| --- | --- |

Frontend framework and development environment.

---

🎨 **Tailwind CSS**

Styling without writing extensive custom CSS.

---

🔍 **Fuse.js**

Fuzzy search without training an ML model.

---

**GitHub + Vercel**

Code repository and free deployment.

We can use AI to generate the implementation, but you should understand what each part does.

### 4. One thing I particularly want you to focus on

Remember that AI steering carries 35 out of 100 points.

I don't want you to blindly ask ChatGPT:

"Build me a company search website."

Instead, we'll work iteratively:

1. Ask AI to inspect the dataset.
2. Discuss the search architecture.
3. Ask it to implement a small feature.
4. Run and test that feature.
5. Identify mistakes.
6. Give targeted corrections.
7. Repeat until the product is polished.

This gives you genuine material to discuss in your submission video.

### My question before we begin

How comfortable are you with Python and basic programming logic?

I know you've worked with Python and C++ in your ML projects, but I want to understand whether you can read and modify code independently or whether we should start by explaining even the basic JavaScript concepts.

We'll adjust the pace accordingly. **I don't want you to submit something impressive-looking that you cannot explain in an interview.**

> where to start

Start with **the dataset, not the code.**

Since you have around three hours and are new to frontend development, the biggest mistake would be jumping straight into React and asking AI to generate the entire website.

We'll work like an engineer building a product, with AI helping us implement it.

I'll guide you through each step, including what to type, where to click, what the code does and how to test it.

## Step 1. Set up your workspace

We'll use four tools:

| Tool | Purpose |
| --- | --- |
|  |  |

| Write and manage code |
|

| Run the React application |
|

| Store your code |
|

| Deploy the website |

All four can be used with free options for this project.

## Step 2. Download and inspect the company dataset

Download the [600-company CSV file](https://careers.filesure.in/public/data/companies.csv).

Then:

1. Open it in Excel or Google Sheets.
2. Look at the column names.
3. Check a few company records.
4. Identify which columns contain current names, previous names, company numbers, state and status.

This is important because we need to understand the actual data before designing the search.

**Don't modify the CSV.** We'll use it as our source dataset.

## Step 3. Install the development environment

- [Download VS Code](https://code.visualstudio.com/).
- [Download Node.js LTS](https://nodejs.org/).

Install both. You don't need to learn either right now.

## Step 4. Understand the actual product

Open [FileSure's existing company search](https://www.filesure.in/search).

Look at:

- How the search bar is presented.
- What information appears in results.
- How company identifiers are displayed.
- The overall colour scheme and branding.

This is the product we are building for, so understanding its existing experience matters.

## Your first checkpoint

**Tell me where you stand right now.**
**1. VS Code**

○  Already installed

◉  **Need to install**

---

**2. Node.js**

○  Already installed

◉  **Need to install**

○  Not sure what it is

---

**3. CSV dataset**

○  Downloaded

◉  **Not downloaded**

We'll take this one step at a time. I won't assume you know React, JavaScript, terminal commands or Git.

**Our goal: you build it, understand it, test it and can confidently defend it in the five-minute video.**

> My setup status: VS Code: installed. Node.js: installed. CSV: downloaded. Guide me through the next step.

Perfect. Your development environment is ready. Now we'll create the actual project.

# Step 5. Create your React project

We'll use Vite, which makes setting up a React application straightforward.

### 1. Open VS Code

1. Open VS Code.
2. Go to **File → Open Folder**.
3. Create a new folder called `filesure-company-search`.
4. Select and open that folder.

### 2. Open the terminal

In VS Code, click:

**Terminal → New Terminal**

A terminal should appear at the bottom of your screen.

You'll see a prompt where you can type commands.

### 3. Create the React application

Copy this command into the terminal and press Enter:

```bash
npm create vite@latest . -- --template react
```

If it asks whether to proceed with installation, type `y` and press Enter.

This creates the initial React project inside your current folder.

### 4. Install the dependencies

Once the previous command finishes, run:

```bash
npm install
```

This downloads the libraries required to run the application.

### 5. Start your development server

Run:

```bash
npm run dev
```

You should see something similar to:

```text
VITE ready

Local: http://localhost:5173/
```

Open that URL in Chrome.

![Learn React – A Handbook for Beginners](https://images.openai.com/static-rsc-4/JJjoY8NN4mpLo5Qp9nBpUmduUee11ORS3W6FSJVNKXfzA2DD9c6dZCibhYEYKedsQ365I9gQ6lBskeqpm3NZ51WA6iSQNnl3ZXGYe52uXkJj2KE0YXDdyQW1Y6ampBI5zNhGcwrIavZEakx0SGYaRbxG5REe7U6tgu-STnm6PrJ8P8MHSEAWDcbc94ZP6Tq1?purpose=fullsize)

(Expected result) You should see the default Vite + React starter page.

### 6. What just happened?

A quick explanation:

- `npm create vite` created the project structure.
- `npm install` installed its dependencies.
- `npm run dev` started a local development server.
- React renders your webpage, and Vite helps you develop it.

You haven't built the FileSure page yet. This is just our foundation.

---

## Your next checkpoint

Please complete these steps and tell me:

1. Did the Vite + React page open successfully?
2. Did you encounter any errors in the terminal?

**If you encounter an error, send me a screenshot of the terminal. Don't try random fixes.**

Once this works, we'll install Tailwind CSS, bring in your CSV dataset and start building the actual company search interface.

> done,

Great! We've got the foundation running. Now let's start turning it into FileSure.

# Step 6. Install Tailwind CSS

Tailwind will help us build a professional interface without writing hundreds of lines of CSS.

### 1. Stop the development server

Go to your VS Code terminal and press:

`Ctrl + C`

### 2. Install Tailwind

Run:

```bash
npm install tailwindcss @tailwindcss/vite
```

### 3. Configure Vite

Open `vite.config.js` in VS Code.

Replace its contents with:

```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

export default defineConfig({
  plugins: [
    react(),
    tailwindcss(),
  ],
})
```

### 4. Configure your CSS

Open `src/index.css`.

Delete its existing contents and replace them with:

```css
@import "tailwindcss";

body {
  margin: 0;
  font-family: Inter, sans-serif;
  background: #f8fafc;
}
```

Save both files.

### 5. Restart the application

```bash
npm run dev
```

Your React application should start normally.

---

# Step 7. Prepare the company dataset

Before designing the search engine, I want to inspect the actual dataset.

In your project folder:

1. Create a folder named `public`.
2. Copy your downloaded CSV into it.
3. Rename the file to `companies.csv`.

Your folder should eventually look like this:

📁 **filesure-company-search**

📁 public

📄 companies.csv

📁 src

📄 package.json

📄 vite.config.js

## Your next checkpoint

Please upload the `companies.csv` file directly here in our conversation.

I want to examine:

- Actual column names and data types.
- How previous company names are represented.
- Whether CIN and LLPIN identifiers share a format.
- Missing values and duplicate records.
- State and company-status distributions.

**Why are we doing this?** Because the search architecture should be designed around the actual dataset, not assumptions.

After that, we'll build the search engine before touching the visual design.

> Can we just hardcode the search logic

Yes, absolutely. In fact, **I recommend implementing the search logic directly in JavaScript rather than building a backend or ML model.**

But there's an important distinction:

- **Hardcoding the search algorithm:** Good.
- **Hardcoding individual company records or search results:** Bad.

We should keep the 600 companies in the CSV and write the search logic ourselves.

### Recommended search architecture

We'll implement four layers:

| Layer | Function |
| --- | --- |
| Data loading | Read the CSV |
| Normalisation | Lowercase, remove punctuation, standardise spaces |
| Matching | Exact, partial and fuzzy matching |
| Ranking | Prioritise the most relevant results |

For fuzzy matching, we can use Fuse.js.

### Example

Suppose the registered company is:

`Reliance Industries Limited`

Our search should ideally behave like this:

| User searches | Expected behaviour |
| --- | --- |
| Reliance Industries Limited | Exact match |
| Reliance Industries | Partial match |
| Relianc Industries | Typo-tolerant match |
| Reliance | Relevant results |
| CIN number | Exact identifier match |

Previous company names should also be searchable.

### My recommendation

Use this architecture:

**User search query**

**↓**

**Query normalisation**

**↓**

**Exact + partial + fuzzy matching**

**↓**

**Relevance ranking**

**↓**

**Filtered company results**

No database, no API, no embeddings, no LLM inference at runtime.

**One caveat:** We should still test the fuzzy matching against real examples from the CSV. A search algorithm that looks good in theory might fail on actual company names and identifiers.

Let's keep it simple, explainable and reliable. That's better engineering for a dataset of 600 records.

> What if store csv file text into vector db and do semantic search when user types in search bar

That's an interesting architectural idea, and it shows your AI/ML instincts. You're essentially proposing to convert the company records into vector embeddings and use similarity search to retrieve relevant companies.

However, **I would not recommend a vector database for this particular assignment.** Here's why.

## 1. How your proposed architecture would work

You could build something like this:

**600 company records (CSV)**

**↓**

Convert company records into text

**↓**

Embedding model

**↓**

Vector database

---

**User enters a search query**
↓

Query embedding + similarity search

**↓**

Ranked company results

This is a perfectly valid architecture for semantic retrieval.

## 2. Why it might be the wrong choice

Consider what FileSure actually wants.

A user searches for:

`Relianc Industries`

They expect to find:

`Reliance Industries Limited`

This is a spelling correction problem, not a semantic understanding problem.

Now consider these requirements:

| Requirement | Vector search | Fuzzy search |
| --- | --- | --- |
| Spelling mistakes | Not reliably | Excellent |
| Exact CIN lookup | Poor without additional logic | Excellent |
| Previous company names | Possible | Excellent |
| Partial company names | Possible | Excellent |
| Semantic queries | Excellent | Limited |
| Implementation complexity | Higher | Lower |

Another problem is that company names are often very similar. Embeddings can place two companies close together even when their legal identities are completely different.

For example, two companies might differ by just one word or a location suffix. We must avoid confusing them.

## 3. What I would build instead: Hybrid search

This is where your ML understanding can actually help.

Combine deterministic matching with fuzzy matching.

**Search query**

**↓**

**Query normalisation**

**↓**

| **Exact matching** CIN, LLPIN, exact names | **Fuzzy matching** Typos, partial names |
| --- | --- |

**↓**

**Weighted relevance ranking**

**↓**

**Company results**

For example, we could initially prioritise:

- Exact company number: highest priority.
- Exact current company name: very high priority.
- Exact previous company name: high priority.
- Partial current name: medium priority.
- Fuzzy name match: lower priority.

These are ranking rules, not fixed scores we should assume without testing.

## 4. When would I actually use vector search?

If FileSure eventually introduces queries like:

- Find companies involved in renewable energy.
- Find companies headquartered in Assam operating in manufacturing.
- Find companies with similar business activities.
- Find companies working in the same industry as Tata Motors.

Then semantic search becomes genuinely useful.

That's a different product capability from finding a legally registered entity by name.

---

## My final recommendation

Build the company search using JavaScript and Fuse.js first.

Don't introduce vector databases just to demonstrate ML knowledge. The assessment rewards architecture and functionality, and unnecessary infrastructure can hurt both.

One more thing: **we should optimise for finding the correct legal entity, not simply returning semantically similar company names.**

That distinction is particularly important when the target users are CAs, lawyers and business owners.

> Fuzzy search in 1 line meaning

Fuzzy search finds relevant matches even when the user's search query contains spelling mistakes, typos, or incomplete words.

> Is it really doable in 3hrs?
> Also i need to send chat link share and chat.md so how to type prompts or can i just ask you to give me exact prompts after whole project to copy paste in a new chat and share

Yes. **A functional, polished and deployable version is absolutely achievable in 3 hours**, especially with AI assistance. But we need to be disciplined about scope.

And regarding the AI chats, I want to address that carefully because it is worth 35% of your assessment.

## 1. Can we finish in 3 hours?

Yes, provided we don't overengineer.

Here's what I consider achievable:

| Feature | Feasibility |
| --- | --- |
| Load all 600 CSV records | Easy |
| Search by current company name | Easy |
| Search by previous company name | Easy |
| Exact CIN/LLPIN search | Easy |
| Typo-tolerant fuzzy search | Easy with Fuse.js |
| State and status filters | Easy |
| Relevant company information cards | Easy |
| Empty and no-result states | Easy |
| Responsive mobile interface | Achievable |
| GitHub + Vercel deployment | Achievable |

What I would avoid:

- Vector databases.
- Custom backend.
- Authentication.
- LLM APIs.
- Complex animations.
- Features not requested in the assignment.

The goal is a small, reliable product, not a complicated technology demonstration.

## 2. How should we handle the AI chat submission?

This is actually very important.

FileSure explicitly wants to see your **real AI conversations, including your own prompts and the AI's mistakes and corrections.**

My recommendation is to use this conversation as your genuine project-development conversation.

You do NOT need to manufacture impressive prompts.

For example, these are perfectly legitimate prompts:

- "Explain how fuzzy search works and whether we need it here."
- "Inspect this dataset and identify potential problems."
- "Build the search functionality, but explain the implementation."
- "The search is returning irrelevant results. Investigate why."
- "Review the mobile layout and suggest improvements."
- "Check whether our implementation handles long queries."

Notice that these are natural engineering interactions, not artificially sophisticated prompts.

### How to submit the chats

1. **Keep using this conversation**
   We'll use it for architecture, implementation, debugging and decisions.
2. **Share the conversation**
   Use ChatGPT's Share option to generate a share link.
3. **Export the actual conversation**
   Use a chat-export browser extension that exports the conversation to Markdown. Check that your own messages and the assistant's responses are fully present.
4. **Add it to GitHub**

   Create this folder in your repository:

   ```text
   ai-chats/
     filesure-development.md
   ```
5. **Verify the export**
   Open the Markdown file and check that the full conversation is readable.

**Important:** Don't ask me to recreate the conversation at the end or generate a supposedly original prompt history. That would violate their explicit requirement. Export the actual conversation.

You can share additional genuine AI conversations too, if you use other tools.

## 3. How I want us to work from now on

I suggest three rules:

1. I'll explain the implementation before or alongside giving you code.
2. You will run the code and report actual errors rather than assuming it works.
3. We'll document real mistakes and corrections as they happen.

This gives you something much more valuable than a working website: the ability to explain your engineering decisions in the interview.

## 4. Our immediate next step

Let's get back to the project.

We have React and Node running, and Tailwind installation is our next setup step.

**One request:** Upload the downloaded `companies.csv` here so I can inspect the actual schema and design the search logic around the real records.

Let's build something worth submitting.

We can absolutely move forward without uploading the CSV right now. The headers you've provided are enough to establish our initial data structure.

Your dataset has these six columns:

| Column | Purpose |
| --- | --- |
| CIN Number | Unique company identification and exact search |
| Name | Current registered company name |
| Old Name | Previous company name |
| State | State-based filtering |
| Incorporation Date | Company identification and additional context |
| Status | Active, inactive, etc. |

### How we'll proceed

I suggest breaking the development into five stages.

**Stage 1: Data handling**

- Keep the original CSV inside the `public` folder.
- Load the 600 records into React.
- Handle missing values and inconsistent formatting.

**Stage 2: Search engine**

Implement a hybrid search system:

1. Exact CIN matching.
2. Exact current and previous name matching.
3. Partial name matching.
4. Fuzzy matching for spelling mistakes.
5. Relevance-based ranking.

**Stage 3: Filters and results**

- State dropdown.
- Company status dropdown.
- Search and filters working together.
- Result cards showing company name, CIN, old name, state, incorporation date and status.

**Stage 4: UI/UX**
Build a professional FileSure-inspired interface with:

- Minimal, clean search experience.
- Clear result hierarchy.
- Helpful empty and no-result states.
- Responsive desktop and mobile layouts.

**Stage 5: Testing and deployment**

- Test misspelled names.
- Test CIN searches.
- Test old company names.
- Test combinations of filters.
- Deploy through Vercel and publish the GitHub repository.

### One architectural decision

I recommend keeping the search engine independent of the UI.

That means we'll have separate files for:

- `dataLoader.js`: Loading company records.
- `search.js`: Search and ranking logic.
- `App.jsx`: Main application and UI.
- `index.css`: Styling.

This will make the implementation easier to debug and explain during your interview.

### One clarification

When you said "create a capital insurance", did you mean **create a couple of sample company records for testing**, or something else?

Once we clarify that, we can start implementing the actual search engine.

Let's start right now. No more planning. We'll build the actual application step by step, and I'll guide you through the commands and code.

Since React and Node.js are already installed, we can jump straight into implementation.

## Step 1: Prepare the project

Open your existing `filesure-company-search` folder in VS Code.

First, make sure your project structure looks like this:

```text
filesure-company-search/
├── public/
│   └── companies.csv
├── src/
│   ├── App.jsx
│   ├── index.css
│   └── main.jsx
├── package.json
└── vite.config.js
```

If you haven't copied the CSV into `public`, do that now.

## Step 2: Install Fuse.js

We'll use Fuse.js for typo-tolerant company searches.

Open the VS Code terminal and execute:

```bash
npm install fuse.js
```

That's our first search dependency.

## Step 3: Create our search engine

Inside `src`, create a new file called:

`search.js`

This file will independently handle:

- Exact CIN matching.
- Current company name matching.
- Previous company name matching.
- Fuzzy matching.
- Search result ranking.

We will keep this separate from the UI so that we can test it independently.

## Step 4: Before writing the code

I want to establish one important thing: we should use your actual CSV column names rather than inventing field names.

Our expected data structure will look something like:

```javascript
{
  cin: "U12345TR2020PTC000001",
  name: "Example Industries Private Limited",
  oldName: "Example Manufacturing Private Limited",
  state: "Tripura",
  incorporationDate: "2020-01-15",
  status: "Active"
}
```

This is only an illustrative record, not an actual company from your dataset.

---

## Your immediate action

Run this command:

```bash
npm install fuse.js
```

Then tell me when it finishes.

**Next, we'll write the actual `search.js` implementation**, test it with sample queries, and then connect it to the React interface.

We'll build one working feature at a time rather than generating the entire application blindly.

Yes! That's exactly the right way to approach it. You're thinking about the architecture correctly.

Let's distinguish between the frontend, backend logic and data flow before writing any code.

## 1. Overall architecture

We'll build a React website with the search engine operating behind the interface.

🖥️

**Frontend: React.js**

Search bar, filters, results, company details

**↓**

Search query + selected filters

🖥️ **Search Engine**

| **Exact matching** CIN and company names | **Fuzzy matching** Typos and partial names |
| --- | --- |

**Ranking + filtering**

Prioritise the most relevant companies

**↓**

Matching company records

**Company Dataset**

CSV containing 600 company records

## 2. Do we actually need a backend?

Here's an important architectural decision.

**I recommend starting without a separate backend server.**

Why?

- We only have 600 records.
- The CSV can be loaded directly into the React application.
- Search and filtering can happen inside the browser.
- We don't need authentication, database queries or server-side processing.

This is called a client-side architecture.

The browser loads the dataset once, and subsequent searches happen locally.

## 3. How the search will actually work

Suppose someone searches for `Relianc Industris`.

Our system:

1. Receives the query from React.
2. Normalises the text.
3. Checks exact CIN and company-name matches.
4. Checks previous company names.
5. Performs fuzzy matching.
6. Ranks the matches.
7. Applies state and status filters.
8. Returns the results to React for display.

The user sees the most relevant company first.

## 4. Our proposed technology stack

| Component | Technology |
| --- | --- |
| Frontend | React.js |
| Styling | Tailwind CSS |
| Dataset | CSV |
| Data processing | JavaScript |
| Fuzzy search | Fuse.js |
| Hosting | Vercel |
| Code repository | GitHub |

## 5. One thing I want you to understand

There are two different architectures we could build:

**Option A: Client-side search**

React loads the CSV and performs all searching in the browser.

**Option B: Backend-powered search**

React sends queries to a backend API, which searches a database and returns results.

For this assignment, Option A is my recommendation. It is simpler, faster to build, and sufficient for 600 records.

We can always introduce a backend if the dataset or requirements grow substantially.

**My suggestion:** Let's settle on Option A and design the search engine independently of React. That gives us clean separation between the interface and the underlying search logic.

You don't need to start coding until you understand this architecture.

**Start with the search logic first, then build the website around it.**

My recommended order:

1. **Data layer:** Load and understand the 600 company records from CSV.
2. **Search engine:** Implement exact, partial and fuzzy matching for CIN, current names and old names.
3. **Testing:** Verify search accuracy using different queries and spelling mistakes.
4. **Frontend:** Build the React interface, search bar, filters and result cards.
5. **Integration:** Connect the search engine to React.
6. **Deployment:** Push to GitHub and deploy on Vercel.

**Why this order?** The search engine is the core functionality. Once it works independently, connecting it to the website becomes much easier.

My recommendation: **Backend-style logic first, frontend second.** We don't need an actual backend server. We'll implement the search engine as a separate JavaScript module.

We'll build the search engine in **four steps**. No frontend work yet.

One clarification: we're calling this the backend logic, but technically it will be a JavaScript search module running in the browser, not a separate server.

## Our search engine architecture

**1. CSV Data Loader**

Read the 600 company records

**↓**

**2. Data Normalisation**

Clean names, CINs and missing values

**↓**

**3. Search Engine**

Exact + partial + fuzzy matching

**↓**

**4. Ranking and Filtering**

Return the most relevant companies

## Step 1: Understand the data

Our six fields will be:

- CIN Number
- Name
- Old Name
- State
- Incorporation Date
- Status

We'll load the CSV and convert each row into a JavaScript object.

## Step 2: Build the search engine

We'll implement these matching strategies:

| Search type | Example |
| --- | --- |
| Exact CIN | Exact identification |
| Exact name | Reliance Industries |
| Old name | Previous registered name |
| Partial name | Reliance |
| Fuzzy name | Relianc Industris |

Fuse.js will handle approximate name matching. Exact CIN matching will use deterministic string comparison.

## Step 3: Rank results

Exact CIN matches should come first, followed by exact current names, exact old names, partial matches and fuzzy matches.

## Step 4: Test independently

Before connecting React, we'll test the engine against actual company records and verify that incorrect matches aren't being prioritised.

---

## Let's begin with the first implementation decision.

Since you have already created the React project, I need one thing:

**Have you copied `companies.csv` into your project's `public` folder?**

If yes, we'll start building the data loader and inspect the actual records before implementing search.

Create a file named **`search.js`** inside your `src` folder and paste this code:

```javascript
import Fuse from "fuse.js";

// 1. Normalise text
const normalize = (value) =>
  String(value || "")
    .toLowerCase()
    .replace(/[^a-z0-9]/g, "");

// 2. Exact and partial matching
export function searchCompanies(companies, query) {
  if (!query.trim()) return [];

  const q = normalize(query);

  const exactCIN = companies.filter(
    (c) => normalize(c.cinNumber) === q
  );

  const exactName = companies.filter(
    (c) => normalize(c.name) === q
  );

  const exactOldName = companies.filter(
    (c) => normalize(c.oldName) === q
  );

  const partialMatches = companies.filter(
    (c) =>
      normalize(c.name).includes(q) ||
      normalize(c.oldName).includes(q)
  );

  // 3. Fuzzy matching
  const fuse = new Fuse(companies, {
    keys: ["name", "oldName"],
    threshold: 0.35,
    includeScore: true,
  });

  const fuzzyMatches = fuse.search(query).map(
    (result) => result.item
  );

  // 4. Combine and rank results
  const rankedResults = [
    ...exactCIN,
    ...exactName,
    ...exactOldName,
    ...partialMatches,
    ...fuzzyMatches,
  ];

  // Remove duplicate companies
  return [
    ...new Map(
      rankedResults.map((c) => [c.cinNumber, c])
    ).values(),
  ];
}
```

**Important:** This assumes your CSV loader maps the columns to `cinNumber`, `name`, and `oldName`. We'll verify the actual mapping before integrating it.

The four components are:

1. Normalisation
2. Exact matching
3. Partial and fuzzy matching
4. Ranking and deduplication

This is our initial implementation, not yet a validated final search engine. We will improve ranking and test typo handling against actual records.

> Tell me the entire folder structure for this project, starting from the frontend basics to backend logic to data, CSV file, and anything we just want to include for this.

For FileSure, I recommend a **React + Vite client-side architecture**, with the search engine separated from the frontend, and the CSV serving as our data source.

Here is the complete folder structure I would use. It is modular enough to demonstrate good engineering practices without overengineering a 600-record project.

## 1. Complete project structure

📁 **filesure-company-search/**

| 📁 **public/** | Data |
| --- | --- |

📄 companies.csv

🖼️ favicon.svg

| 📁 **src/** | Application |
| --- | --- |

📄 main.jsx

📄 App.jsx

📄 index.css

📁 **components/**

SearchBar.jsx

FilterPanel.jsx

CompanyCard.jsx

ResultsList.jsx

EmptyState.jsx

Header.jsx

📁 **services/**

companyLoader.js

📁 **search/**

search.js

normalize.js

ranking.js

📁 **hooks/**

useCompanies.js

useCompanySearch.js

📁 **utils/**

formatDate.js

csvParser.js

| 📁 **tests/** | Testing |
| --- | --- |

search.test.js

normalization.test.js

📁 **ai-chats/**

filesure-development.md

---

📄 package.json

📄 vite.config.js

📄 index.html

📄 .gitignore

📄 README.md

## 2. What each section does

| Folder/file | Responsibility |
| --- | --- |
| `public/` | Original company dataset |
| `components/` | Reusable frontend elements |
| `services/` | Loading company data |
| `search/` | Search, matching and ranking logic |
| `hooks/` | Connecting search and data to React |
| `utils/` | CSV parsing and formatting helpers |
| `tests/` | Search quality and edge-case testing |
| `ai-chats/` | Actual AI conversation exports |

### 3. How the application components connect

**Frontend components**

SearchBar + FilterPanel

**↓**

**React hooks**

useCompanySearch

**↓**

**Search engine**

search.js + normalize.js + ranking.js

**↓**

**Company data loader**

companyLoader.js + csvParser.js

**↓**

**companies.csv**

600 company records

## 4. Do we need a separate backend folder?

No. This is an important distinction.

We are not building a traditional backend with Node.js APIs, Express, MongoDB or PostgreSQL.

Our search engine is a separate JavaScript module that runs in the browser.

For this dataset, that is sufficient. The CSV will be publicly accessible through the deployed application, so this architecture is appropriate only because the assignment uses public, fictional company data.

## 5. What I recommend we actually implement

Don't create every file immediately. Build progressively.

| Priority | Files to implement |
| --- | --- |
| First | `companyLoader.js`, `csvParser.js` |
| Second | `normalize.js`, `search.js`, `ranking.js` |
| Third | `search.test.js`, `normalization.test.js` |
| Fourth | `App.jsx`, `SearchBar.jsx`, `CompanyCard.jsx` |
| Fifth | Filters, empty states, responsive styling |
| Final | README, deployment, AI chat exports |

**My advice:** Keep this architecture as our blueprint, but don't spend the three-hour assignment creating folders that we may never use. Implement the essential modules first, and add abstractions only when they provide a real benefit.

The strongest submission will be one where you can explain the entire journey from CSV ingestion to the final ranked search result.

> So there are two questions. Say there is a JS logic running inside a server. Is it safe to use? I mean will our code, will our sensitive code get exposed to the user? Secondly, is there a better way for this project?

These are two very good architectural questions. And the distinction matters because it affects how we should build FileSure.

## 1. Is JavaScript running in the browser safe? Can users see our code?

First, let's distinguish two things.

**Client-side JavaScript (browser):**

- The browser downloads your JavaScript files.
- Users can inspect them through Chrome Developer Tools.
- They can view your search algorithms, ranking logic and application code.
- Minification and obfuscation make code harder to read, but do not make it secret.

**Server-side JavaScript (backend):**

- JavaScript runs on a server that you control.
- The browser sends a request to an API.
- The server executes the search logic and returns matching results.
- Users can see the API requests and responses, but cannot directly inspect your server-side source code.

**Client-side architecture**

Browser downloads React + search logic

↓

Search executes inside browser

Simple deployment, but code is publicly inspectable.

---

**Server-side architecture**

React frontend

↓

Backend API request

↓

Private server-side search logic

↓

Results returned to browser

Backend source code remains private.

One important caveat: even with a backend, never send passwords, API secrets or private company information to the frontend. Only return the information the user is authorized to see.

## 2. Is there a better architecture for FileSure?

Yes. We have two realistic options.

| Criteria | Option A: Client-side | Option B: Backend API |
| --- | --- | --- |
| Frontend | React | React |
| Search logic | Browser | Server |
| Data | CSV loaded in browser | Server-side dataset |
| Code visibility | Search logic exposed | Search logic private |
| Deployment | Vercel | Vercel + backend hosting |
| Complexity | Low | Medium |
| Scalability | Limited by client resources | Better control over larger datasets |

### My preferred architecture for a production-style FileSure application

**React frontend**

Search interface, filters, results

**↓**

**REST API**

HTTP requests and JSON responses

**↓**

**Python FastAPI backend**

| **Search service** Exact + fuzzy matching | **Filter service** State + status |
| --- | --- |

**↓**

**Database**

Company records and previous names

Since you already know Python and FastAPI from your AI/ML work, this architecture might actually be more comfortable for you than writing the search engine in JavaScript.

We could use:

- React + Tailwind for frontend.
- FastAPI for backend.
- RapidFuzz for typo-tolerant matching.
- SQLite for the 600 records, or even load the CSV directly into memory initially.
- Vercel for frontend hosting and a free backend host for the API.

## 3. But what should we choose for this take-home assignment?

My recommendation is slightly nuanced.

My recommendation

**React + FastAPI + RapidFuzz + CSV**

Why?

1. You already know Python, so you can understand and defend the backend.
2. The search logic stays separate from the frontend.
3. You can demonstrate API architecture and proper separation of concerns.
4. You avoid spending too much time learning JavaScript search implementation.
5. You can test search functionality independently through API requests.

However, a backend adds deployment complexity, and the assignment only has 600 records. A client-side implementation is perfectly defensible too.

**I would not introduce a database or vector DB just for architectural sophistication.**

---

## One decision before we proceed

**Which architecture should we commit to?**

◉  ****Option A: React + FastAPI**
Python backend, private search logic, REST API. More engineering and deployment work.**

○  **Option B: React + JavaScript**
Everything runs in the browser. Simpler, quicker and sufficient for 600 records.

I lean towards FastAPI because it aligns with your existing Python skills, but we should make the decision based on the three-hour deadline, not on which architecture sounds more sophisticated.

> I mean both the options has their own advantages, but as of now I have to show the best solution to the evaluators. I just wanted to let them know that I know all the stuff and not just worry about the deadline. So just let me know. In either case, I'll let you go through the ISO. The time may not matter as much as you think, but just let me know which is the best option. Accuracy all the possibilities

My recommendation is **React + FastAPI + PostgreSQL (or SQLite initially) + RapidFuzz**.

If your objective is to demonstrate strong engineering decisions, rather than simply finish with the fewest technologies, I'd choose a proper frontend-backend architecture.

However, I would make one important distinction: using more technologies does not automatically make the solution better. The quality of the search architecture matters much more.

## 1. The architecture I'd choose

🖥️

**Frontend: React + Tailwind CSS**

Search interface, filters, results, responsive design

**↓**

REST API / JSON

**Backend: Python + FastAPI**

Request validation, search orchestration, API endpoints

**↓**

| **Search Engine**   🔍 RapidFuzz + exact matching + ranking | **Data Layer** SQLite + company records |
| --- | --- |

Initial deployment can use SQLite. PostgreSQL is a future scaling option.

## 2. Why this is the better choice

| Evaluation criterion | How this architecture helps |
| --- | --- |
| AI steering | You can demonstrate AI-assisted frontend and backend development |
| System architecture | Clear separation of frontend, API, search and data |
| Functionality | Independent search engine with multiple matching strategies |
| Presentation | React allows a polished, responsive interface |
| Design | Tailwind enables consistent styling |

It also lets you use your existing Python knowledge instead of learning an entirely new backend ecosystem.

## 3. The search engine is where we can differentiate

I would not simply implement one fuzzy-search function.

I'd build a multi-stage retrieval and ranking pipeline.

| Stage | Technique | Purpose |
| --- | --- | --- |
| 1 | Normalisation | Standardise names and identifiers |
| 2 | Exact matching | CIN, current name, old name |
| 3 | Prefix/substring matching | Incomplete company names |
| 4 | Fuzzy matching | Typographical errors using RapidFuzz |
| 5 | Ranking | Prioritise relevance |
| 6 | Filtering | State and company status |

For example, if someone searches for `Relianc Industris`, we should retrieve the correct registered entity even with both spelling errors.

We should also make sure that an exact CIN match always outranks a fuzzy company-name match.

One additional feature worth considering is a *Did you mean?* suggestion for queries that return no results.

## 4. What about the database?

I'd start with SQLite, not PostgreSQL.

Why?

- Only 600 records.
- No need for database infrastructure.
- Persistent structured storage.
- SQL queries and filtering.
- Easy migration to PostgreSQL later.

We can import the CSV into SQLite and create appropriate indexes on CIN and frequently queried fields.

## 5. Deployment architecture

- Frontend: Vercel
- Backend: Render or another suitable free-tier Python hosting provider
- Database: SQLite initially, with persistent storage configured if the host supports it.

One production consideration: a temporary filesystem on a hosting platform can erase SQLite data during restarts or redeployments. We'd need persistent storage or a managed database for reliable deployment.

---

## 6. Final technology selection

| **Recommended stack** | Selected |
| --- | --- |

**React.js**

Frontend

**Tailwind CSS**

Styling

**Python FastAPI**

Backend API

**RapidFuzz**

Fuzzy matching

**SQLite**

Database

**Pandas**

Initial CSV ingestion and validation

**Vercel + Render**

Deployment

**One final architectural decision:** I would not use embeddings or a vector database in the primary company-name retrieval pipeline. Legal entity identification requires precision, and lexical matching is more appropriate for the specified requirements.

We can discuss semantic search as a future extension, but shouldn't complicate the core product.

My position is clear: build the React + FastAPI architecture. Make the search engine accurate, explainable, independently testable and well documented. That will demonstrate much more engineering maturity than simply adding a long list of technologies.

> Also remember, I will just host or deploy the project in pre-declared such as Streamlit or GitHub Simplicity deployment providers. So make sure you consider that as well. And just let me know which is the final architecture we're going to use and proceed with. Just write a short reply for this prompt and not a long essay

Let's finalize this:

Final architecture

**React + FastAPI + SQLite + RapidFuzz**

| Layer | Technology |
| --- | --- |
| Frontend | React.js + Tailwind CSS |
| Backend | Python + FastAPI |
| Search | RapidFuzz + exact/partial matching + ranking |
| Database | SQLite |
| Data ingestion | Pandas + original CSV |
| Deployment | GitHub + Render |

**One deployment consideration:** GitHub Pages only hosts static frontend applications, not FastAPI. We'll use Render for the backend and Vercel for React, or choose a suitable single-platform alternative if deployment simplicity is more important.

We'll keep vector databases and LLMs out of the core search engine.

**Decision: This is our final architecture. No more stack changes.** Let's proceed with it.

> Where is actually between the website logic matching and server-side logic? Is that in short?

The distinction is:

- **Website logic (React):** Search bar, filters, user interactions, displaying results.
- **Server-side logic (FastAPI):** Receives search queries, runs exact and fuzzy matching using RapidFuzz, ranks results and applies filters.
- **Database (SQLite):** Stores the 600 company records.

**Data flow:** React → FastAPI API → Search Engine → SQLite → Ranked results → React UI.

So, all actual company-search and matching logic will remain on the backend, keeping its source code separate from the publicly accessible frontend.

> No, I'm asking the  JavaScript logic which is also running in the browser side and the FastAPI logic which runs server side. What exactly is the difference and how is it, how does it matter for even a manager as well as a company or a

Ah, now I understand. You're asking why we would have JavaScript logic in the browser AND Python logic in FastAPI, and whether both are necessary.

The distinction is important.

## 1. JavaScript logic (client-side)

Runs inside the user's browser.

Examples:

- Detecting when the user types.
- Debouncing search requests.
- Checking whether the search box is empty.
- Managing selected filters.
- Displaying loading indicators.
- Updating search results without refreshing the page.

**Visibility:** Users can inspect this code.

## 2. Python logic (server-side)

Runs on your backend server.

Examples:

- Searching the 600 company records.
- Exact CIN matching.
- Fuzzy company-name matching.
- Ranking relevant results.
- Applying database filters.
- Validating requests and handling errors.

**Visibility:** Users cannot directly inspect your backend source code.

## 3. How they work together

**React / JavaScript**

Captures search input and manages UI

**↓**

HTTP request: GET /api/companies/search?q=Relianc

**FastAPI / Python**

Executes search and ranking

**↓**

**SQLite database**

Company records

**↓**

**JSON response**

Ranked company results

**↓**

**React displays results**

## 4. Why does this matter to a company?

Imagine FileSure eventually has 10 million company records.

| Concern | Why server-side search helps |
| --- | --- |
| Security | Search implementation stays private |
| Scalability | Centralised infrastructure handles large datasets |
| Data control | Company records aren't all downloaded to every browser |
| Consistency | Everyone uses the same search algorithm |
| Maintenance | Improve search logic without redeploying the frontend |
| Performance | Database indexing and server-side optimisation |

**My recommendation:** Keep JavaScript responsible for the user experience and Python responsible for business logic, search and data access.

That's a clean separation of responsibilities, and it's the architecture we'll use.

> Then let's, you know, finalize the design direction, architecture, design architecture, and then setting up the final folder tree for this project. Also, some, I mean if there are one-line terminal commands to, you know, create the entire folder tree, just let me know. In this folder tree, create all the required folders

Let's lock the product direction and architecture before writing any more code. We'll establish the project structure once, then implement each layer independently.

# 1. Final design direction

I recommend a **premium, minimalist B2B SaaS interface**.

The target users are Chartered Accountants, lawyers, company secretaries and business owners. They need to find the correct legal entity quickly, not explore a flashy dashboard.

![Sprouts.ai Reviews 2026: Details, Pricing, & Features | G2](https://images.openai.com/static-rsc-4/Jid0jJVJZ5kISOr9DbAK4LX7Mv-Bu0WrN3IlyEPXRMFW_a4oaM0LkWqs3j8PfAWR4NPsiaxr7EEPxb9xkjFTDLsUORLf68EJ40jQlcAHX7tJfW_lcFO8wqY-eyvHm_aIs5EyVlym6Fh-Uo1HjBTV62hfzKy9lo80rOfsciWjDuTAAPKxoYURg8VTzW0cviOt?purpose=fullsize) ![Premium Firmenbuchdaten & Unternehmensanalysen | firmenbuch.ai](https://images.openai.com/static-rsc-4/c98KVMTA9FPnvnF3UQLSkPyEi3Qt0epymYiY11jOoQQBcsk-zASCwMKp6tTI5ezlnMq16F6bxf7u1v51pO6N2aW392_5EIjycEwgJ-8AriDEuzSqjdG6wVSCPA0f042_joQCO3EgV1Z8qa3FGK5NIfA8nq13Ky7b2locfe9ZMUyUn8PiXNQ2sLpOWlf2VxVc?purpose=fullsize) ![What’s new? - September, 2024](https://images.openai.com/static-rsc-4/I-HBpaCweUDxGKJgYdEkuHeCEx2TghgQ710tEb6rjOZfpO-T4OfzxPZxzmQiIIFtN3AL7azvC1mI16QFPyhC_nnYckpU579cxwQBvQudKzhEAtKuwneXrhHPdyaN9lp3uDh4tY9N0jAAEVDn1nG-RujX-JiWhz_MkmGgQzF9M0VmkIBsZNTHn0iH-FWalljX?purpose=fullsize) ![Avis sur le site d’information sur les entreprises, Infonet](https://images.openai.com/static-rsc-4/Fk8zYlyo82jEoM-jx8zXauRaRYtbWcYlzfy69PYLlYOeDTKon0l97lyM7nvBQ_1c2tTOcnKU1rRR14WD2PcLtu60yGeH43HfD3DeHpSEo3RBjQ_73XkkTeoyrKCQGLcTallOBV5s40_Se7wQiDuxPu2cnGv2aJF4sofbzC72Y0C-vTVi66hlBPkLVGyYBBME?purpose=fullsize) ![Wirtschafts-Compass Organisations- und Personensuche](https://images.openai.com/static-rsc-4/E58Gzjj--IJAFA6mEyQ3KgGp_8jZhddPL4nCay8Vn3KRlpsgqLwGgqXbYcogTegRkSrEk-hoV0Fn0VEY7Wk7PPRG37BSo5hwyRIawFL8vG6wGPIj4XgfXOe8nQp5hgC91BP9b283m1GmYj60ecsgprX_WguQJLbuZjsI211MmQLiJZJsMVQeGl9dC_9b92va?purpose=fullsize) ![Unified Agentic Stack for Enterprise Automation | AutomatR](https://images.openai.com/static-rsc-4/25D_0gp39X_mQPqjbusNgwoNKGksOkuz_CvzWYYddU06fQU8HukUBQC9gFPJNl1qeLWy6JDkL2uMUAJthTRLbaLZ_MNVgwIsOBcX5bQP1DZX4EdG1PPuqXGvLBl0DowKo8InF-_kiI9Rl7w7s9xNeeBRQI2c5_qQNdKsdZBSC4UgXRUWCYTKfrH-Dz54nw1y?purpose=fullsize) ![Use your customer lists in search with Crunchbase Business – Crunchbase | Knowledge Center](https://images.openai.com/static-rsc-4/UUSafY83W4qKCzQPT38QpYBgn2ghhU4Ka-uDoc7tDXec3N_xFcDIqLw0Qi2izW6GAGhCkZtkliGDuClV1wHysMLSY6Nj97o-_FEwJeLKXr8g5lufLXGBnHaMSsbaCbP4E08mWUi_2nyqZIq1Gv_mqHzLMxqtHPoXeFfc6BmvMuRndXaJAEzersFoifOochkN?purpose=fullsize) ![DueDil-Wojciech Omiotek](https://images.openai.com/static-rsc-4/kqPa7hYikh8HUgq7AP713CcFrk0zARzjWsiI1I6plyNaIZDoOHP3-P1X-hPuKXlqJdNjky_3XFpZ3s7u9oH5lze7ZD0pdzFSgoW6kqWU3ugXTttdfeL_Oftqit1cE4oA-2AKEsVfmyxBRgfcolTztdoWOkOOuVd-s0VNAxlLSbqLk5X7_-D0OuSj5daJcRYf?purpose=fullsize) ![Pinterest | Ui design dashboard, Web ui design, Web application design](https://images.openai.com/static-rsc-4/YNmFAwuaft_M-7_L6_2c7K2vkYs_yAhXjt1UanvICBTVfHZj2h9BYdhV2SDgukNbfZzy2v2sj-7scIHtjGuA0Pa4Yy7Ple2Jk__gehJ1jW48TZcpx9nAPnMnB8Vb_B-DTdYVsZpe3gRTKxnXJcwFNyeeRQATwLkADYsnLXtW3LR4_K8YW0QVxC6SWXZdzx_6?purpose=fullsize) ![HR & Payroll Platform – SaaS Web App Dashboard by Mohaiminul Islam for Tenso UI UX Agency on Dribbble](https://images.openai.com/static-rsc-4/4AF9kwVahxeaV62XcCRzjX0UMiqegrVzqAf_mtHtKknCMW6MbnJSlGFv993tbUYZsxfZ3fzVGFCPZEAwBGdjKAL6tM2Se56m_YVjIgqObdaGy82hcGCpaH-2j0ay5jbWIsDs9NpVZeqzTm_1R2v6OmbPsHNdCmUN-UlJkMKqKKjpEs3rDMRyFau_WPmJCujs?purpose=fullsize) ![D&B Hoovers: Prospección Internacional | CIAL D&B](https://images.openai.com/static-rsc-4/cXOcUihcWqFzxNc3LuYzZZzFFRk4EfFo2dVfn8OKvBxqT4oWNByQVfLAI0WEZk6ujJvEMm4r8tEswF-ftq6wbzQVel3IqQ9UlhbPgASVx2TsB8ZYN-tBSuwMJcGPBQtKaWSmLY4DDeJ7Q5X3KU3oHL2nZMDoAFn_5cAVWcWBWQH1ZDp7QvQGi_6FTmDn5Ljt?purpose=fullsize) ![Turn your documents into an active resource with Nobly Insight ⏤ Nobly](https://images.openai.com/static-rsc-4/GCSh4Xrz8OFERgdkCCUMvEIko6fluyuEE2k2R6kSX6di68Pgjsvrtr_xr7Q7xoungYz7egJFaZsNJea1jx4xx474RPTsnkOPAP1O-6DU63D2YgyOjBHELlqaZrbaYMbctQXeaIdEAE3p0IkMAXUukEqj52Nw1hDoawACjWll39_8Kk-F7WcoB-QmU00QsNOj?purpose=fullsize) ![Prospector: AuditMiner's Solution To Find Your Next EBP Audit](https://images.openai.com/static-rsc-4/2hvV-026Ty7nZDHBPVUFEVm3ChDXzuZV0msqqp9jQbpEJZVwLN9uTSlX6-5kyoCxVmM-bwjG2Bea32TH_JMxQqZDIj5cIelHlGi6fq0jm6Sfb4XXeHi9D1FzFNIVMuiPfNTUckEf8CLASI7nAp1kUGsuJbetIAo6mOlQlHscyGGuRlKMzvC5ajPpnxSguik_?purpose=fullsize) ![Liminal - The Way Enterprises Securely Leverage Generative AI](https://images.openai.com/static-rsc-4/yMuGbm412OQIECoCjNpMtuqm4pdjOHgHzSn-jdnfoS_EoR63a_QoRvKRp-nY3o3l_HcCtyO4eE4r5JaeFX6D_kgzugvft392yuAZ4t2IWrwR6_KKrDPDANiWg0-lhdo3ZGQleJBUVArDHPtGQUlcRw04GCU6-Fnefy6BkULER4xFhxxv47PBI8lZR645Ryay?purpose=fullsize) ![Transactions Page by Arip for kiwari on Dribbble](https://images.openai.com/static-rsc-4/QPa5qLhrWyY80FVFN63MUHazJYAEbD_kI-Q6QU_Z0dd8gAG7qSytZn_KsekyU6n7aKm9xX2V5bWhfb787Le9i5cpbCiBJf4ri5E94D5QUMT_KQYUrgdZ7rn8PU0_PNYovZroxdyZuAvq-uVMtOjPSexvYmZWtmJL3mAcc72jP9WYK_uP6dT1_1eVOehFn6yW?purpose=fullsize)

**Visual direction**

- Background: Off-white / very light grey.
- Primary color: Deep navy.
- Accent: Muted blue.
- Typography: Inter.
- Cards: White, subtle borders, minimal shadows.
- Layout: Spacious, structured and information-dense without clutter.

### Proposed homepage

# FileSure

Company Registry

# Find any Indian company.

Search by company name, previous name or CIN.

Search company name or CIN...

State

All states

Status

All statuses

**Example company result**

Illustrative preview, not an actual dataset record.

## ABC Industries Private Limited

CIN: U12345TR2020PTC000001

---

State: Tripura (Active)

Incorporated: 15 January 2020

FileSure | Indian Company Intelligence

# 2. Final technical architecture

(Architecture locked)

| Layer | Technology | Responsibility |
| --- | --- | --- |
| Frontend | React + Vite | User interface |
| Styling | Tailwind CSS | Design system |
| API | FastAPI | Communication layer |
| Search engine | Python + RapidFuzz | Exact, partial, fuzzy matching |
| Database | SQLite | Company records |
| Data ingestion | Pandas | CSV validation and import |
| Testing | Pytest | Backend search testing |
| Frontend hosting | Vercel | Website |
| Backend hosting | Render | API server |
| Repository | GitHub | Source control |

**Separation of responsibilities:**

- JavaScript handles user interaction and API communication.
- Python handles search, matching, ranking and filtering.
- SQLite stores company records.
- React displays the returned results.

No vector database or LLM inference in the primary search pipeline.

# 3. Final folder structure

Since you already created a Vite React project, we'll retain its root structure rather than unnecessarily nesting another frontend folder inside it.

**filesure-company-search/**

**Frontend**

public/

favicon.svg

src/

App.jsx

main.jsx

index.css

components/

Header.jsx

SearchBar.jsx

FilterPanel.jsx

CompanyCard.jsx

ResultsList.jsx

EmptyState.jsx

services/

api.js

hooks/

useCompanySearch.js

---

**Backend**

backend/

app/

main.py

api/routes/search.py

core/config.py

db/database.py

models/company.py

schemas/company.py

services/company_search.py

utils/normalization.py

data/

companies.csv

tests/

test_search.py

test_api.py

requirements.txt

---

**Testing and documentation**

ai-chats/

filesure-development.md

docs/

architecture.md

---

package.json

vite.config.js

index.html

.gitignore

.env.example

README.md

# 4. Create the folder structure with one command

Since you're using Windows and VS Code, open the integrated terminal and make sure you're inside `filesure-company-search`.

Use **PowerShell** and paste this single command:

```powershell

$dirs = @(
"src/components",
"src/services",
"src/hooks",
"backend/app/api/routes",
"backend/app/core",
"backend/app/db",
"backend/app/models",
"backend/app/schemas",
"backend/app/services",
"backend/app/utils",
"backend/data",
"backend/tests",
"ai-chats",
"docs"
); $dirs | ForEach-Object { New-Item -ItemType Directory -Force -Path $_ | Out-Null }; Write-Host "FileSure project folders created successfully!"
```

This creates all the required directories without overwriting your existing React project files.

**Important:** Put your CSV in `backend/data/companies.csv`, not `public/companies.csv`. Since our search is server-side, the frontend does not need direct access to the source dataset.

# 5. Implementation order

Once the folders are created, we'll follow this sequence:

1. **Backend data ingestion:** Read CSV, validate columns, clean records and populate SQLite.
2. **Search engine:** Exact CIN, exact names, old names, partial matching, RapidFuzz and ranking.
3. **FastAPI:** Create search and filter endpoints.
4. **Frontend:** Build the homepage, search interface, filters and results.
5. **Integration:** Connect React to FastAPI.
6. **Testing:** Validate search accuracy, errors, empty queries and long inputs.
7. **Deployment:** GitHub, Vercel and Render.

---

**Your immediate next action:** Run the PowerShell command above. Once the folder tree is created, we'll start with the backend data ingestion, because the actual CSV schema and data quality should determine how the search engine is designed.

> folder striucture done, onw what?

Great. Now we start with the **backend data layer**, before building the search algorithm.

Our first objective is to take the 600 records from CSV, validate them and store them in SQLite.

## Step 1. Put the CSV in the correct location

Move your downloaded file to:

```text
filesure-company-search/
└── backend/
    └── data/
        └── companies.csv
```

The CSV should have these six columns:

- CIN Number
- Name
- Old Name
- State
- Incorporation Date
- Status

## Step 2. Create a Python virtual environment

Open the VS Code terminal at your project root.

Run:

```powershell
cd backend
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, tell me. We'll use an alternative.

## Step 3. Install backend dependencies

Create `backend/requirements.txt`:

Install:

```powershell
pip install -r requirements.txt
```

We'll add testing and database dependencies if needed later. SQLite itself is already included with standard Python.

## Step 4. Our first backend module

We'll create `backend/app/services/data_loader.py`.

Its responsibilities will be:

1. Read the CSV using Pandas.
2. Validate the six expected columns.
3. Handle missing old names and other optional fields.
4. Standardize company records.
5. Prepare the records for SQLite ingestion.

We should not write this blindly until we've inspected the actual CSV headers and a few sample records.

---

First milestone

**CSV → Validation → Clean company records → SQLite**

### Tell me two things:

1. Have you moved `companies.csv` into `backend/data/`?
2. Does `python --version` work in your VS Code terminal?

Once confirmed, we'll implement the data loader and database initialization.

> rquirementst pinstalled, dataloader_py folder created

Perfect. Next, let's implement the **CSV ingestion and validation layer**.

One correction: `data_loader.py` should be a Python file inside `backend/app/services/`, not a folder.

### Step 1. Verify the structure

```text
backend/
├── app/
│   └── services/
│       └── data_loader.py
├── data/
│   └── companies.csv
└── requirements.txt
```

### Step 2. Add this code to `data_loader.py`

```python

import pandas as pd
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parents[2] / "data" / "companies.csv"

REQUIRED_COLUMNS = [
    "CIN Number",
    "Name",
    "Old Name",
    "State",
    "Incorporation Date",
    "Status"
]

def load_companies():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_PATH}")

    df = pd.read_csv(CSV_PATH)

    # Validate dataset schema
    missing = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    # Clean missing values
    df = df.fillna("")

    # Standardise column names
    df = df.rename(columns={
        "CIN Number": "cin_number",
        "Name": "name",
        "Old Name": "old_name",
        "State": "state",
        "Incorporation Date": "incorporation_date",
        "Status": "status"
    })

    # Remove surrounding whitespace
    for column in df.columns:
        df[column] = df[column].astype(str).str.strip()

    # Remove records without company identifiers
    df = df[df["cin_number"] != ""]

    return df.to_dict(orient="records")

if __name__ == "__main__":
    companies = load_companies()

    print("Total companies:", len(companies))
    print("Sample record:", companies[0] if companies else "No records found")
```

### Step 3. Test it

From the `backend` directory, run:

```powershell
python -m app.services.data_loader
```

### Expected output

```text
Total companies: 600
Sample record: {...}
```

The actual count may differ if the dataset contains invalid records.

**Important:** We are only loading and validating the CSV right now. We haven't inserted anything into SQLite yet.

Tell me the output, especially the company count and whether you get any errors.

> give me the modiffied standardiing column name snippet. these are names in csv file company_number,name,old_name,state,incorporated,status,paid_up_capital_inr

Replace your existing column validation and renaming snippets with these:

```python
REQUIRED_COLUMNS = [
    "company_number",
    "name",
    "old_name",
    "state",
    "incorporated",
    "status",
    "paid_up_capital_inr"
]
```

**Column standardisation:**

```python
df = df.rename(columns={
    "company_number": "cin_number",
    "name": "name",
    "old_name": "old_name",
    "state": "state",
    "incorporated": "incorporation_date",
    "status": "status",
    "paid_up_capital_inr": "paid_up_capital"
})
```

This gives us consistent internal field names while preserving all seven original data fields.

**One recommendation:** Keep `paid_up_capital` in the dataset. It can help distinguish companies with similar names in the search results.

> python -m app.services.data_loader
> Traceback (most recent call last):
>   File "C:\Users\debun\AppData\Local\Programs\Python\Python310\lib\runpy.py", line 196, in _run_module_as_main
>     return _run_code(code, main_globals, None,
>   File "C:\Users\debun\AppData\Local\Programs\Python\Python310\lib\runpy.py", line 86, in _run_code
>     exec(code, run_globals)
>   File "C:\Users\debun\OneDrive - iitr.ac.in\Desktop\filesure\backend\app\services\data_loader.py", line 55, in <module>
>     companies = load_companies()
>   File "C:\Users\debun\OneDrive - iitr.ac.in\Desktop\filesure\backend\app\services\data_loader.py", line 28, in load_companies
>     raise ValueError(f"Missing columns: {missing}")
> ValueError: Missing columns: {'cin_number'}
> (venv) PS C:\Users\debun\OneDrive - iitr.ac.in\Desktop\filesure\backend>

The issue is straightforward: your validation is expecting `cin_number`, but your CSV actually contains `company_number`.

We need to validate against the **original CSV headers**, then rename them internally.

### Fix 1: Check your `REQUIRED_COLUMNS`

Replace it with:

```python
REQUIRED_COLUMNS = [
    "company_number",
    "name",
    "old_name",
    "state",
    "incorporated",
    "status",
    "paid_up_capital_inr"
]
```

### Fix 2: Keep your renaming dictionary

```python
df = df.rename(columns={
    "company_number": "cin_number",
    "name": "name",
    "old_name": "old_name",
    "state": "state",
    "incorporated": "incorporation_date",
    "status": "status",
    "paid_up_capital_inr": "paid_up_capital"
})
```

### Fix 3: Run again

```powershell
python -m app.services.data_loader
```

**Why this happened:** Validation happens before renaming. We were accidentally checking for the internal field name instead of the original CSV column name.

No need to change anything else.

> why company number and not cin number. remove fluff from code and dont use extra brain like using cin_number unless mentioned in problem statement

You're right. We should preserve the original column names from the CSV. No unnecessary renaming or assumptions.

**Remove the entire `df.rename()` block.**

Use the original fields directly:

```python
REQUIRED_COLUMNS = [
    "company_number",
    "name",
    "old_name",
    "state",
    "incorporated",
    "status",
    "paid_up_capital_inr"
]

missing = set(REQUIRED_COLUMNS) - set(df.columns)

if missing:
    raise ValueError(f"Missing columns: {missing}")

df = df.fillna("")

for column in df.columns:
    df[column] = df[column].astype(str).str.strip()

return df.to_dict(orient="records")
```

From now on, we'll use the exact CSV column names throughout the project. No unnecessary abstractions or renaming.

> full code give me again

Replace the entire contents of `backend/app/services/data_loader.py` with:

```python

import pandas as pd
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parents[2] / "data" / "companies.csv"

REQUIRED_COLUMNS = [
    "company_number",
    "name",
    "old_name",
    "state",
    "incorporated",
    "status",
    "paid_up_capital_inr"
]

def load_companies():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_PATH}")

    df = pd.read_csv(CSV_PATH)

    missing = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    df = df.fillna("")

    for column in REQUIRED_COLUMNS:
        df[column] = df[column].astype(str).str.strip()

    return df.to_dict(orient="records")

if __name__ == "__main__":
    companies = load_companies()

    print("Total companies:", len(companies))
    print("Sample record:", companies[0] if companies else "No records found")
```

Run from the `backend` directory:

```powershell
python -m app.services.data_loader
```

This preserves all seven original CSV column names without unnecessary transformations.

> correctly working now, next code

Next: **SQLite database setup and CSV ingestion.** We'll store all 600 company records in a local database.

### 1. Create `backend/app/db/database.py`

Paste this entire code:

### 2. Run it

From the `backend` directory:

```powershell
python -m app.db.database
```

Expected output:

```text
Imported 600 companies into SQLite.
```

A new file will appear:

```text
backend/data/companies.db
```

### 3. Our progress

Completed

CSV loading and validation.

Next milestone

SQLite database ingestion.

After this, we'll implement the actual search engine using **RapidFuzz**, including exact company-number matching, current and old names, typo tolerance and relevance ranking.

> done

Great. Now we build the **actual search engine**, the core of FileSure.

Create `backend/app/services/company_search.py`.

Paste this code:

```python

from rapidfuzz import fuzz, process
from app.db.database import get_connection

def search_companies(query, state=None, status=None, limit=20):
    if not query or not query.strip():
        return []

    query = query.strip()

    with get_connection() as conn:
        conn.row_factory = __import__("sqlite3").Row

        cursor = conn.cursor()

        cursor.execute("SELECT * FROM companies")
        companies = [dict(row) for row in cursor.fetchall()]

    results = []

    for company in companies:
        score = 0

        company_number = company["company_number"] or ""
        name = company["name"] or ""
        old_name = company["old_name"] or ""

        # Exact company number match
        if query.lower() == company_number.lower():
            score = 100

        # Exact current name match
        elif query.lower() == name.lower():
            score = 95

        # Exact previous name match
        elif old_name and query.lower() == old_name.lower():
            score = 90

        else:
            # Partial and fuzzy name matching
            current_score = fuzz.WRatio(query, name)
            old_score = fuzz.WRatio(query, old_name) if old_name else 0

            score = max(current_score, old_score)

            if query.lower() in name.lower():
                score = max(score, 85)

            if old_name and query.lower() in old_name.lower():
                score = max(score, 80)

        if score < 45:
            continue

        if state and company["state"].lower() != state.lower():
            continue

        if status and company["status"].lower() != status.lower():
            continue

        company["match_score"] = round(score, 2)
        results.append(company)

    results.sort(key=lambda x: x["match_score"], reverse=True)

    return results[:limit]

if __name__ == "__main__":
    results = search_companies("Reliance")

    for company in results:
        print(
            company["name"],
            company["company_number"],
            company["match_score"]
        )
```

### 2. Test the search engine

From your `backend` directory:

```powershell
python -m app.services.company_search
```

This uses `Reliance` as an initial test query. We'll replace it with actual dataset-driven test cases once we inspect the records.

**Note:** This is our first working ranking implementation, not the final accuracy-validated version. The next iteration should improve short-query handling, CIN normalization, ranking calibration and search tests.

Tell me whether it runs successfully and what results it returns.

> python -m app.db.database
> Imported 600 companies into SQLite.
> (venv) PS C:\Users\debun\OneDrive - iitr.ac.in\Desktop\filesure\backend> python -m app.services.company_search
> Quillon Agro India Private Limited U91543WB1991PTC100411 56.25
> Everline Electricals India Private Limited U29657RJ2015PTC103288 56.25
> Everline Healthcare Private Limited U42594TN2009PTC114933 56.25
> Everline Infra (India) Private Limited U94447TG1988PTC117947 56.25
> Everline Logistics Private Limited U42261UP1988PTC121098 56.25
> Everline Software India Private Limited U84112MH2011PTC126304 56.25
> Bluepeak Healthcare Private Limited U26088TG2021PTC126852 56.25
> Everline Steels Limited U15437KA2015PLC132332 56.25
> Everline Electricals India Private Limited U14877WB2011PTC132880 56.25
> Everline Packaging India Limited U27117GJ2000PLC136305 56.25
> Everline Chemicals Private Limited U90804TG1989PTC137264 56.25
> Everline Steels India Private Limited U92869KA2004PTC141374 56.25
> Chandika Agro Private Limited U27698TG2006PTC141511 56.25
> Everline Chemicals Private Limited U43669UP1991PTC141785 56.25
> Everline Agro India Private Limited U43122DL1989PTC146854 56.25
> Everline Software India Private Limited U29561TG2021PTC149320 56.25
> Everline Packaging Private Limited U22249TG2009PTC150005 56.25
> Everline Software India Private Limited U51533UP2022PTC151375 56.25
> Everline Agro Private Limited U55060GJ1987PTC151649 56.25
> Everline Steels Private Limited U75622MH2000PTC154800 56.25
> (venv) PS C:\Users\debun\OneDrive - iitr.ac.in\Desktop\filesure\backend>

Good. Database ingestion is working, but we've identified an important issue in the search engine.

**All results have the same score of 56.25**, including companies that don't appear related to "Reliance".

This is a ranking-quality problem. We shouldn't move to the API until we fix it.

### Why is this happening?

`fuzz.WRatio()` can produce non-zero similarity scores for unrelated short queries. Our current threshold of 45 is too permissive.

### Replace `company_search.py` with this improved version

```python

from rapidfuzz import fuzz
from app.db.database import get_connection

def normalize(value):
    return "".join(
        char.lower()
        for char in str(value or "")
        if char.isalnum()
    )

def search_companies(query, state=None, status=None, limit=20):
    query = normalize(query)

    if not query:
        return []

    with get_connection() as conn:
        conn.row_factory = __import__("sqlite3").Row
        companies = [
            dict(row)
            for row in conn.execute("SELECT * FROM companies").fetchall()
        ]

    results = []

    for company in companies:
        number = normalize(company["company_number"])
        name = normalize(company["name"])
        old_name = normalize(company["old_name"])

        if query == number:
            score = 100

        elif query == name:
            score = 98

        elif old_name and query == old_name:
            score = 95

        elif query in name:
            score = 90

        elif old_name and query in old_name:
            score = 85

        else:
            score = max(
                fuzz.ratio(query, name),
                fuzz.ratio(query, old_name) if old_name else 0
            )

        if score < 65:
            continue

        if state and company["state"].lower() != state.lower():
            continue

        if status and company["status"].lower() != status.lower():
            continue

        company["match_score"] = round(score, 2)
        results.append(company)

    results.sort(key=lambda x: x["match_score"], reverse=True)

    return results[:limit]

if __name__ == "__main__":
    results = search_companies("Reliance")

    for company in results:
        print(company["name"], company["company_number"], company["match_score"])
```

### Test again

```powershell
python -m app.services.company_search
```

This version uses normalized strings and a stricter similarity threshold.

**One limitation:** This is still a baseline. We'll subsequently improve token-level matching, short-query handling and old-name ranking using actual test cases.

Once we get sensible results, we'll build the FastAPI endpoints.

> no output on running uodated company_search

That's because the updated code filters out every result below a score of 65. It may be returning an empty list for `Reliance` because that company doesn't exist in your fictional dataset.

Let's verify rather than guess.

### Step 1. Replace the test block at the bottom with:

```python
if __name__ == "__main__":
    results = search_companies("Reliance")

    print("Results found:", len(results))

    for company in results:
        print(
            company["name"],
            company["company_number"],
            company["match_score"]
        )
```

### Step 2. Run:

```powershell
python -m app.services.company_search
```

### Step 3. Test an actual company name

If Reliance returns zero, try a name that actually exists in your CSV.

**Send me the output.** I want to calibrate the matching threshold against your actual 600 records instead of arbitrarily lowering it.

> ok its now working correctly, i searched for "chandika" and it returned all 20 companies that has chandika. verified from manually searching through search bar in csv file

Perfect. That gives us our first verified search case.

We've confirmed:

- SQLite successfully stores all 600 records.
- Search retrieves matching company names.
- Partial name matching works.
- Results are consistent with the CSV.

**Next step: Build the FastAPI layer.**

We'll expose the search engine through an API endpoint:

`GET /api/companies/search?q=chandika`

The API will return ranked company records in JSON, allowing React to communicate with the Python backend.

We'll also add state and status filters through query parameters.

Let's move to `backend/app/main.py` and `backend/app/api/routes/search.py`.

> ok write the code for main.py

Create or replace `backend/app/main.py` with:

```python

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.search import router as search_router

app = FastAPI(title="FileSure Company Search API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(search_router, prefix="/api")

@app.get("/")
def home():
    return {"message": "FileSure API is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}
```

This sets up:

- FastAPI application.
- CORS for React frontend communication.
- Search route registration.
- Root and health-check endpoints.

**Next:** We'll create `backend/app/api/routes/search.py` to expose your existing search engine through `/api/companies/search`.

> yeah go ahead

Create or replace `backend/app/api/routes/search.py` with:

### Run the API

From the `backend` directory:

```powershell
uvicorn app.main:app --reload
```

### Test it in your browser

Open:

Try:

```text
GET /api/companies/search?q=chandika
```

You can also test filters:

```text
/api/companies/search?q=chandika&state=Tripura&status=Active
```

Expected

JSON containing the query, result count and matching company records.

Once this works, we'll test the API responses and then connect the React frontend.

> yeah its working correctly and expected json is returned.  but the issue is that if we are searching a compnay using old name then it returns companies that are currnetly using the old name as its new name  for example if we search "manthan" it returns companies with name=manthan and not companies with old name=manthan. old name is completely out of picture as of now

I found the issue. It's a **matching priority problem**.

Currently, your code checks whether the query exists in the current company name before checking the old name. Also, `max()` selects only the highest score without telling us which field matched.

Let's fix this properly.

### Replace `company_search.py` with:

```python

from rapidfuzz import fuzz
from app.db.database import get_connection

def normalize(value):
    return "".join(
        char.lower()
        for char in str(value or "")
        if char.isalnum()
    )

def search_companies(query, state=None, status=None, limit=20):
    query = normalize(query)

    if not query:
        return []

    with get_connection() as conn:
        conn.row_factory = __import__("sqlite3").Row
        companies = [
            dict(row)
            for row in conn.execute("SELECT * FROM companies").fetchall()
        ]

    results = []

    for company in companies:
        number = normalize(company["company_number"])
        name = normalize(company["name"])
        old_name = normalize(company["old_name"])

        score = 0
        matched_on = ""

        if query == number:
            score = 100
            matched_on = "company_number"

        elif query == name:
            score = 98
            matched_on = "name"

        elif old_name and query == old_name:
            score = 97
            matched_on = "old_name"

        elif old_name and query in old_name:
            score = 95
            matched_on = "old_name"

        elif query in name:
            score = 90
            matched_on = "name"

        else:
            current_score = fuzz.ratio(query, name)
            old_score = fuzz.ratio(query, old_name) if old_name else 0

            if old_score > current_score:
                score = old_score
                matched_on = "old_name"
            else:
                score = current_score
                matched_on = "name"

        if score < 65:
            continue

        if state and company["state"].lower() != state.lower():
            continue

        if status and company["status"].lower() != status.lower():
            continue

        company["match_score"] = round(score, 2)
        company["matched_on"] = matched_on

        results.append(company)

    results.sort(key=lambda x: x["match_score"], reverse=True)

    return results[:limit]

if __name__ == "__main__":
    results = search_companies("manthan")

    print("Results found:", len(results))

    for company in results:
        print(
            company["name"],
            "| Old name:", company["old_name"],
            "| Matched on:", company["matched_on"],
            "| Score:", company["match_score"]
        )
```

### What changed?

1. Old-name exact and partial matches are explicitly prioritised.
2. Current-name and old-name matches are evaluated separately.
3. Every result now includes `matched_on`, identifying which field matched.
4. Old-name matches receive a higher priority than ordinary current-name substring matches.

### Test it

Restart or let Uvicorn reload, then visit:

`/api/companies/search?q=manthan`

Check whether results include companies whose `old_name` contains Manthan.

**Important:** This is a ranking correction, not a guarantee that every old-name match appears within the first 20 results. We'll validate that against your CSV and adjust the ranking if necessary.

> let me know the matching logic used here once again. bcz currently companies with old name=manthan has higher matching score and appears raaned higher than companies with name=manthan

Currently, our matching logic follows this priority:

### Matching hierarchy

| Priority | Condition | Score |
| --- | --- | --- |
| 1 | Exact company number | 100 |
| 2 | Exact current name | 98 |
| 3 | Exact old name | 97 |
| 4 | Partial old name | 95 |
| 5 | Partial current name | 90 |
| 6 | Fuzzy match | 65 to 100 |

### Why old-name matches can rank higher

For example, searching `manthan`:

- Company A: `name = Manthan Industries`
- Company B: `old_name = Manthan Industries`

Company B receives 95 for a partial old-name match, while Company A receives 90 for a partial current-name match.

Therefore, Company B ranks higher.

### My recommended correction

For a company directory, current registered names should generally rank above previous names.

I'd change the hierarchy to:

1. Exact company number: 100
2. Exact current name: 98
3. Exact old name: 95
4. Partial current name: 90
5. Partial old name: 85
6. Fuzzy current name: 80 to 89
7. Fuzzy old name: 70 to 79

**Important:** These are ranking scores, not percentages of search accuracy. We should also avoid letting fuzzy matches outrank exact matches.

This way, searching `manthan` prioritizes companies currently registered under that name, while still finding companies that previously used it.

> also  why is a limit on 20 currently?

The limit is currently set to **20 results** to prevent the API from returning an unnecessarily large response.

It comes from two places:

1. In `company_search.py`:
   ```python
   def search_companies(query, state=None, status=None, limit=20):
   ```
2. In `search.py`:
   ```python
   limit: int = Query(20, ge=1, le=100)
   ```

The API can return up to 100 if requested, for example:

```text
/api/companies/search?q=manthan&limit=50
```

**My recommendation:** Keep the default at 20 for now. It is enough for a clean search-results page, and users can request more if needed. We can later add pagination or a "Load more" option if the dataset grows.

> i feel currently its getting hardcoded. liek if i search "mnthan", it gives 0 results while it should show most nearest results liek manthan (new name) and manthan (old name).

You're right. The current logic is too restrictive for typo handling.

For `mnthan`, the search should recognize that it is probably a misspelling of `manthan` and return companies where **Manthan appears as either the current name or the old name**.

The issue is that `fuzz.ratio()` compares the entire normalized strings. A short query against a longer company name can get a surprisingly low score. We should use `fuzz.partial_ratio()` alongside a better ranking strategy.

Let's replace the matching logic rather than keep adding hardcoded exceptions.

### Updated `company_search.py`

Replace the existing `search_companies()` function with this:

```python

from rapidfuzz import fuzz
from app.db.database import get_connection
import sqlite3

def normalize(value):
    return "".join(
        char.lower()
        for char in str(value or "")
        if char.isalnum()
    )

def get_similarity(query, value):
    if not value:
        return 0

    return max(
        fuzz.ratio(query, value),
        fuzz.partial_ratio(query, value)
    )

def search_companies(query, state=None, status=None, limit=20):
    query = normalize(query)

    if not query:
        return []

    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        companies = [
            dict(row)
            for row in conn.execute(
                "SELECT * FROM companies"
            ).fetchall()
        ]

    results = []

    for company in companies:
        number = normalize(company["company_number"])
        name = normalize(company["name"])
        old_name = normalize(company["old_name"])

        if state and company["state"].lower() != state.lower():
            continue

        if status and company["status"].lower() != status.lower():
            continue

        # Company number matching
        if query == number:
            priority = 1000
            similarity = 100
            matched_on = "company_number"

        # Current company name matching
        elif query == name:
            priority = 900
            similarity = 100
            matched_on = "name"

        elif query in name:
            priority = 800
            similarity = get_similarity(query, name)
            matched_on = "name"

        elif len(query) >= 3 and get_similarity(query, name) >= 65:
            priority = 700
            similarity = get_similarity(query, name)
            matched_on = "name"

        # Previous company name matching
        elif old_name and query == old_name:
            priority = 600
            similarity = 100
            matched_on = "old_name"

        elif old_name and query in old_name:
            priority = 500
            similarity = get_similarity(query, old_name)
            matched_on = "old_name"

        elif old_name and len(query) >= 3 and get_similarity(query, old_name) >= 65:
            priority = 400
            similarity = get_similarity(query, old_name)
            matched_on = "old_name"

        else:
            continue

        company["match_score"] = round(similarity, 2)
        company["matched_on"] = matched_on
        company["_rank"] = priority + similarity / 100

        results.append(company)

    results.sort(
        key=lambda x: x["_rank"],
        reverse=True
    )

    for company in results:
        company.pop("_rank", None)

    return results[:limit]
```

### What changes now?

| Search query | Expected behavior |
| --- | --- |
| `manthan` | Exact and partial current-name matches first, followed by old-name matches |
| `mnthan` | Finds close spellings such as Manthan |
| `manthn` | Finds likely typo matches |
| `chandika` | Finds matching names and old names |
| Exact company number | Highest priority |

**Important ranking principle:** Current company names take priority over old names. Within each category, closer text matches rank higher.

Test these queries before moving on. In particular, check `mnthan`, `manthan`, and `manthn` and verify that the returned companies are genuinely relevant. A fuzzy threshold of 65 is an initial setting, not a universally optimal value. We can tune it against the actual 600-company dataset.

> missed the logic of old name="search input"

You're right. I missed the **exact old-name match** as a distinct case in the intended ranking.

If the query exactly matches `old_name`, it should be returned with a high score, but below an exact or partial current-name match.

The correct priority should be:

1. Exact company number
2. Exact current name
3. Partial current name
4. Exact old name
5. Partial old name
6. Fuzzy current name
7. Fuzzy old name

For example, searching `manthan` should return:

- Companies whose current name is `Manthan` first.
- Companies whose current name contains `Manthan` next.
- Companies whose old name is exactly `Manthan` next.
- Companies with approximate old-name matches after that.

This preserves old-name discoverability without letting historical names outrank current-name matches.

> can we use llm calls to search?

We can, but **I wouldn't use an LLM for the primary search engine** in this assignment.

Here's why:

- **Accuracy:** Company names and company numbers need precise matching. LLMs can overlook exact matches or generate irrelevant suggestions.
- **Latency:** Every search could require an external API call.
- **Cost:** Repeated searches mean repeated API charges.
- **Deployment:** You would need an API key and an external model provider.

### What I'd recommend instead: Hybrid search

**1. Exact matching**

Company number, current name, and old name.

Highest priority

---

**2. Fuzzy matching**

RapidFuzz handles typos like `mnthan` → `Manthan`.

---

**3. Semantic matching**

Optional LLM assistance for ambiguous searches or interpreting natural-language queries.

---

**4. Results**

Ranked company records retrieved from SQLite, never generated by the LLM.

### Where an LLM could genuinely help

Suppose someone searches:

- "Companies previously known as Manthan"
- "Active companies in Maharashtra"
- "Find the company with number X"

An LLM could interpret the natural-language request and convert it into structured search parameters. FastAPI would then execute the actual search against SQLite.

**My recommendation:** Build the core search with RapidFuzz first, then optionally add an LLM query-understanding layer. This demonstrates practical AI integration without compromising search reliability.

It also gives you a stronger architecture to explain during the evaluation.

> updated code with all edge cases handled and not limiting results to only top 20 results

Yes. Let's make the search logic more complete and remove the default 20-result restriction.

The updated implementation will handle:

- Exact company number, current name, and old name.
- Partial matches in both current and old names.
- Typographical errors such as `mnthan`, `manthn`, and `manthaan`.
- Current-name matches ranked above old-name matches of the same matching type.
- Old-name exact matches even when the current name is different.
- State and status filters.
- All relevant matching results, not just the top 20.

## 1. Updated `company_search.py`

Replace the entire file with:

```python

import sqlite3

from rapidfuzz import fuzz

from app.db.database import get_connection

def normalize(value):
    """Normalize text for case-insensitive, punctuation-insensitive matching."""
    return "".join(
        char.lower()
        for char in str(value or "")
        if char.isalnum()
    )

def similarity(query, value):
    """Compare a query against a company field."""
    if not query or not value:
        return 0

    return max(
        fuzz.ratio(query, value),
        fuzz.partial_ratio(query, value)
    )

def get_match(query, value):
    """
    Return match category and similarity for a field.
    Categories: exact, partial, fuzzy, or none.
    """
    if not value:
        return "none", 0

    if query == value:
        return "exact", 100

    if query in value:
        return "partial", similarity(query, value)

    # Avoid unreliable fuzzy matches for very short queries.
    if len(query) < 3:
        return "none", 0

    score = similarity(query, value)

    if score >= 70:
        return "fuzzy", score

    return "none", score

def search_companies(query, state=None, status=None):
    query = normalize(query)

    if not query:
        return []

    with get_connection() as conn:
        conn.row_factory = sqlite3.Row

        companies = [
            dict(row)
            for row in conn.execute(
                "SELECT * FROM companies"
            ).fetchall()
        ]

    results = []

    # Higher category priority means a stronger match.
    priority = {
        "company_number_exact": 700,
        "company_number_partial": 650,
        "name_exact": 600,
        "old_name_exact": 550,
        "name_partial": 500,
        "old_name_partial": 450,
        "name_fuzzy": 400,
        "old_name_fuzzy": 350,
    }

    for company in companies:
        # Apply filters
        if state and company["state"].strip().lower() != state.strip().lower():
            continue

        if status and company["status"].strip().lower() != status.strip().lower():
            continue

        number = normalize(company["company_number"])
        name = normalize(company["name"])
        old_name = normalize(company["old_name"])

        candidates = []

        # Company number matching
        if query == number:
            candidates.append(("company_number_exact", 100))

        elif query in number:
            candidates.append(("company_number_partial", 100))

        # Current name matching
        current_type, current_score = get_match(query, name)

        if current_type != "none":
            candidates.append(
                (f"name_{current_type}", current_score)
            )

        # Old name matching, independently evaluated.
        old_type, old_score = get_match(query, old_name)

        if old_type != "none":
            candidates.append(
                (f"old_name_{old_type}", old_score)
            )

        if not candidates:
            continue

        # Choose the strongest match for this company.
        best_match = max(
            candidates,
            key=lambda item: (
                priority[item[0]],
                item[1]
            )
        )

        match_type, match_score = best_match

        company["match_score"] = round(match_score, 2)
        company["matched_on"] = (
            "company_number"
            if match_type.startswith("company_number")
            else "name"
            if match_type.startswith("name")
            else "old_name"
        )
        company["match_type"] = match_type.replace("_", " ")

        company["_rank"] = (
            priority[match_type],
            match_score
        )

        results.append(company)

    # Sort by match category first, similarity second.
    results.sort(
        key=lambda company: company["_rank"],
        reverse=True
    )

    # Internal ranking field should not be returned by the API.
    for company in results:
        company.pop("_rank", None)

    return results

if __name__ == "__main__":
    test_queries = [
        "manthan",
        "mnthan",
        "manthn",
        "chandika"
    ]

    for test_query in test_queries:
        results = search_companies(test_query)

        print(f"\nQuery: {test_query}")
        print(f"Results found: {len(results)}")

        for company in results:
            print(
                company["name"],
                "| Old name:", company["old_name"],
                "| Matched on:", company["matched_on"],
                "| Match type:", company["match_type"],
                "| Score:", company["match_score"]
            )
```

## 2. Update `search.py`

Remove the `limit` parameter entirely so the API returns every matching company.

```python

from fastapi import APIRouter, Query

from app.services.company_search import search_companies

router = APIRouter(
    prefix="/companies",
    tags=["Companies"]
)

@router.get("/search")
def search(
    q: str = Query(..., min_length=1),
    state: str = None,
    status: str = None
):
    results = search_companies(
        query=q,
        state=state,
        status=status
    )

    return {
        "query": q,
        "total": len(results),
        "results": results
    }
```

## 3. Expected matching behavior

| Query | Matching behavior |
| --- | --- |
| `manthan` | Exact current name, exact old name, partial and fuzzy matches |
| `mnthan` | Approximate matches for Manthan |
| `manthn` | Typo matches for Manthan |
| `chandika` | Current and previous company names |
| Exact company number | Exact company-number match |
| Partial company number | Companies containing that number |

The ranking is based on match category first and similarity second. An exact old-name match can therefore rank above a fuzzy current-name match, while a partial current-name match ranks above a partial old-name match.

## 4. Test these cases

After saving, restart FastAPI and test:

```text
http://127.0.0.1:8000/api/companies/search?q=mnthan

http://127.0.0.1:8000/api/companies/search?q=manthan

http://127.0.0.1:8000/api/companies/search?q=chandika
```

Also test a query that exactly matches an old name while the corresponding current name is completely different.

**One important note:** This implementation evaluates all 600 records, so there is no result cap. The fuzzy threshold of 70 is a starting point that we should validate against the actual dataset. It is not possible to guarantee that every typo will be recognized without testing and tuning.

My suggestion is to validate the search behavior against a set of known current-name, old-name, and typo queries before we move to the frontend.

> ok now its all working.
> two questions before we move
> is it currently searching the whole 600 recoreds? if yes its not production level right?

Yes. Currently, **every search scans all 600 company records**.

Here's what happens:

1. SQLite fetches all 600 records using `SELECT * FROM companies`.
2. Python iterates through every record.
3. RapidFuzz compares the query against the company number, current name, and old name.
4. Matching records are ranked and returned.

### Is this production-level?

Not necessarily a problem at 600 records. In fact, it is perfectly reasonable for this assignment.

However, it is not the most scalable architecture.

| Dataset size | Current approach |
| --- | --- |
| 600 records | Easily manageable |
| 10,000 records | Still potentially manageable |
| 100,000 records | Starts becoming inefficient |
| 1 million+ | Needs a more scalable search strategy |

These are indicative, not strict performance thresholds.

### What would a more production-oriented approach look like?

I'd improve it in stages:

1. **SQLite indexes:** Index company number, current name, and old name for fast exact lookups.
2. **SQL filtering:** Apply state and status filters inside SQLite rather than after fetching everything.
3. **Candidate retrieval:** Retrieve likely matches from SQLite instead of loading the entire database.
4. **Fuzzy ranking:** Run RapidFuzz only on those candidates.
5. **Pagination:** Return results in pages rather than sending potentially thousands of records at once.

**Recommended architecture**

User search query

**↓**

SQLite indexed candidate retrieval

**↓**

RapidFuzz ranking on candidates

**↓**

Ranked, paginated results

**My recommendation:** Don't overengineer this for 600 records. But implementing indexed retrieval, SQL-side filtering, and pagination would make the architecture stronger while keeping SQLite and RapidFuzz.

One important detail: ordinary SQLite indexes won't accelerate arbitrary substring or typo searches by themselves. We'll need a suitable candidate-retrieval strategy to preserve the current typo-matching behavior.

> let's atleast build this project for something that's scalable for even 1m+ records. let me know code changes

Absolutely. If we want this project to be designed for **1 million+ company records**, I would make one important architectural change now: move from SQLite to **PostgreSQL with trigram-based indexed search**.

We can retain Python, FastAPI, and RapidFuzz. We don't need an LLM or a vector database.

The biggest problem with the current implementation isn't just SQLite. It's that Python retrieves all records and compares every company on every search. We need to move candidate retrieval into the database.

## 1. New architecture

**React + Vite frontend**

Search input, filters, pagination

**↓**

**FastAPI backend**

Validation, query processing, API responses

**↓**

**PostgreSQL + pg_trgm**

Indexed exact, substring and typo candidate retrieval

**↓**

**Ranked and paginated results**

Only relevant candidates are returned

PostgreSQL's `pg_trgm` extension supports indexed similarity searches, which is particularly useful for misspellings such as `mnthan` and `manthn`.

## 2. Changes to the project

| Existing | New |
| --- | --- |
| SQLite | PostgreSQL |
| Fetch all 600 records | Indexed candidate retrieval |
| Python-side filtering | SQL-side filtering |
| Python-side ranking | Database-side ranking |
| No result pagination | Limit and offset pagination |
| SQLite indexes | GIN trigram indexes |

## 3. Install the new dependency

From your backend virtual environment:

```bash
pip uninstall -y
pip install "psycopg[binary]"
```

Keep your existing FastAPI, Pandas, and RapidFuzz dependencies. Add this to `requirements.txt`:

```text
psycopg[binary]
```

## 4. Replace `backend/app/db/database.py`

We will use a PostgreSQL connection through an environment variable rather than hardcoding database credentials.

Notice the additional search columns:

- `name_search`
- `old_name_search`
- `company_number_search`

These contain normalized versions of the original values. We preserve your original CSV column names and original values.

## 5. Update the search service

The biggest improvement is here.

Instead of fetching every company, PostgreSQL retrieves likely candidates using indexed conditions. We then rank those candidates.

Replace `backend/app/services/company_search.py`:

One implementation detail to validate during testing: the fuzzy matching threshold and ranking bands should be calibrated against your dataset. We should also add dedicated tests for short queries and company-number typos.

## 6. Update the API route

Replace `backend/app/api/routes/search.py`:

Now the API supports:

```text
/api/companies/search?q=mnthan&page=1&page_size=25

/api/companies/search?q=mnthan&page=2&page_size=25

/api/companies/search?q=manthan&state=Tripura&status=Active
```

This doesn't cap the total matching records at 25. It returns 25 per page and reports the total number of matches.

## 7. Data ingestion changes

Your current `data_loader.py` reads the CSV correctly. Keep the original CSV column names.

However, we must change the database import process to insert normalized search columns too.

For a million records, I recommend PostgreSQL's `COPY` mechanism instead of inserting records one at a time. It is substantially more efficient for bulk imports.

The ingestion process will be:

1. Read the CSV in batches.
2. Normalize company number, current name, and old name.
3. Bulk-load records into PostgreSQL.
4. Create or refresh indexes after a large initial import.
5. Run `ANALYZE companies` so PostgreSQL can plan queries efficiently.

We should also add a unique constraint on `company_number` if the dataset guarantees that every company number is unique.

## 8. What happens to deployment?

- Frontend: Vercel remains suitable.
- Backend: Render remains an option.
- Database: Use a managed PostgreSQL instance.
- Credentials: Store `DATABASE_URL` as a backend environment variable, never in React.

Your existing SQLite database won't automatically transfer. We'll need to import `companies.csv` into the new PostgreSQL database.

---

## One important distinction

Scalable design

This architecture is a much better foundation for 1 million+ records, but it isn't automatically proven to handle that volume. We still need load testing, query-plan inspection with `EXPLAIN ANALYZE`, connection pooling, and appropriate database sizing.

**My suggested implementation order:**

1. Switch the database to PostgreSQL.
2. Build bulk CSV ingestion.
3. Add trigram indexes.
4. Implement indexed search and pagination.
5. Test correctness against the existing 600 records.
6. Benchmark with a generated dataset of 1 million records.

I would complete these backend changes before touching the React frontend. That way, we preserve the existing UI contract as much as possible while upgrading the search engine.

> so what to do now?

Let's do this incrementally. **Don't replace all your existing files at once.** We'll migrate the backend while keeping the working version safe.

### Our next steps

1. **Install PostgreSQL locally**
   Set up PostgreSQL and the `pg_trgm` extension.
2. **Connect FastAPI to PostgreSQL**
   Replace the SQLite connection with PostgreSQL connection settings.
3. **Migrate the 600 companies**
   Import your existing CSV, preserving all seven original column names.
4. **Create search indexes**
   Add GIN trigram indexes for current names, old names, and company numbers.
5. **Replace search logic**
   Implement indexed candidate retrieval, ranking, state/status filtering, and pagination.
6. **Test scalability**
   Test correctness on 600 records, then benchmark against 1 million generated records.

### First, let's check your environment.

Are you currently using Windows with VS Code, and do you already have PostgreSQL installed?

I'll guide you through the migration one step at a time, with the exact commands and code changes.

> before we finalise the architecture, lets revisit what the PS says. and then letme know if sqlite is good or postgresql is better
>
>
> ## The task: build a company search
>
>
> People rarely type a company’s name the way it’s registered. Build a search page over our list of 600 made-up companies that finds the right one anyway. It should:
>
>
> - Find companies by name, old name or company number, even with a spelling mistake
> - Show enough to tell two similar companies apart
> - Filter by state and status
> - Make it clear when nothing matches, and what to try next
>
>
> [**Download the company list (CSV)**](https://careers.filesure.in/public/data/companies.csv)
>
>
>
>
>
> Then put the page online on any free host (GitHub Pages, Vercel, Netlify, …).
>
>
>
>
>
> **How we assess the project.** AI steering 35 points, system architecture 20, functionality 20, presentation 15 and design 10. We use automated checks and AI to assess submissions and rank qualified projects for interview slots. Design it as if it were going live on filesure.in tomorrow, for CAs, lawyers and business owners. We will judge:
>
>
> - How clear and pleasant it is to use, the first time, with no instructions
> - Layout, typography, spacing and colour
> - How it looks and works on a phone as well as on a laptop
> - What it shows when the input is empty, wrong, or very long"

After revisiting the actual problem statement, I would **keep SQLite for this project. I would not migrate to PostgreSQL right now.**

And I want to correct our earlier direction: designing for 1 million records is not the same as solving the assignment well. We should optimize for what FileSure is actually evaluating.

## 1. What does the problem statement really require?

The dataset contains only **600 fictional companies**.

The core challenge is not database scalability. It is search quality.

| Requirement | What it actually demands |
| --- | --- |
| Current company name | Exact, partial and fuzzy matching |
| Old company name | Search historical names independently |
| Company number | Exact and typo-tolerant matching |
| Spelling mistakes | Robust fuzzy matching |
| Similar companies | Useful company details and ranking |
| State and status | Reliable filtering |
| No matches | Helpful suggestions and recovery |
| Very long input | Input validation and graceful handling |
| Mobile and desktop | Responsive frontend |

Notice that none of these requirements specifically demands PostgreSQL.

## 2. SQLite vs PostgreSQL

| **SQLite** | My recommendation |
| --- | --- |

### Best fit

- Zero database server setup.
- Easy deployment and maintenance.
- More than sufficient for 600 records.
- Supports indexes and full-text search.
- Can support larger datasets depending on workload.

---

**PostgreSQL**

### Better for larger production workloads

- Strong concurrent access support.
- Advanced indexing, including `pg_trgm`.
- Better suited to a growing multi-user application.
- Requires database hosting and configuration.
- More operational complexity.

| Consideration | SQLite | PostgreSQL |
| --- | --- | --- |
| 600 records | Excellent | Excellent |
| Fuzzy search | RapidFuzz | RapidFuzz + pg_trgm |
| Concurrent writes | Limited | Strong |
| Deployment complexity | Low | Higher |
| Scaling to 1M records | Possible, workload-dependent | Better suited |
| Assignment suitability | Excellent | More than necessary |

## 3. What architecture would I actually submit?

### FileSure Company Search

Recommended architecture

**React + Vite + Tailwind CSS**

Search interface, filters, results, responsive design

**↓**

**FastAPI**

API endpoints, validation, filtering and pagination

**↓**

**Search service**

Exact matching + RapidFuzz + ranking

**↓**

**SQLite**

600 company records, indexed fields

### 4. What I would improve in our existing implementation

We don't need a database migration. We need to strengthen the existing architecture:

1. **Database indexes:** Index company number, normalized current name, old name, state and status.
2. **Candidate retrieval:** Avoid loading all records into Python on every request. Use SQL to retrieve candidates, then RapidFuzz to rank them.
3. **Search quality:** Preserve independent matching for current names and old names, including typo matching.
4. **Pagination:** Return manageable result pages without losing access to other matches.
5. **Input handling:** Handle empty strings, excessive input length, punctuation and very short queries.
6. **Deployment:** Ensure SQLite database persistence on the backend host.

One important deployment consideration: Render's ephemeral filesystem can lose SQLite data after a restart or redeployment. We need a persistent disk or another host with persistent storage.

## 5. How this affects the evaluation

The architecture section is worth 20 points, but the search functionality, AI steering and presentation together account for 70 points.

I would rather spend time demonstrating:

- Why RapidFuzz was chosen over an LLM for deterministic company identification.
- How current and previous company names are ranked.
- How typo tolerance works.
- How we handle ambiguous results.
- Why the interface makes it easy to distinguish similar companies.
- How we tested edge cases.

These are much more directly connected to the assessment.

## Final decision

Keep SQLite

**SQLite + FastAPI + RapidFuzz is the right architecture for this assignment.**

PostgreSQL would become worthwhile if FileSure were actually deploying a growing, heavily concurrent company-search product with a much larger dataset.

Let's not introduce unnecessary infrastructure just to claim scalability. Let's build a clean, well-engineered solution that meets the brief and can evolve when the requirements grow.

> final code blocks for all files.

Let's finalize the **SQLite + FastAPI + RapidFuzz** architecture and consolidate the code into one consistent version.

I'll include the complete backend, frontend, configuration files, and tests, with:

- Exact, partial and fuzzy matching across current names, old names and company numbers.
- Current-name matches ranked ahead of equivalent old-name matches.
- State and status filters.
- No arbitrary 20-result cap, with pagination.
- SQLite indexes and efficient candidate retrieval.
- Empty, invalid, very long and typo-heavy query handling.
- Proper API error handling and CORS configuration.
- A responsive React search interface.

**One clarification before I generate the complete project:** Do you want the final code for the entire project, including React frontend, or only the backend files we've been developing so far?

> only the backend files that we worked just now

Perfect. We'll finalize only the backend, retaining SQLite and your existing CSV structure.

## Final backend structure

```text
backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes/
│   │       ├── __init__.py
│   │       └── search.py
│   ├── db/
│   │   ├── __init__.py
│   │   └── database.py
│   └── services/
│       ├── __init__.py
│       ├── data_loader.py
│       └── company_search.py
├── data/
│   ├── companies.csv
│   └── companies.db
├── tests/
│   └── test_search.py
└── requirements.txt
```

## 1. `requirements.txt`

```text
fastapi
uvicorn[standard]
pandas
rapidfuzz
pytest
httpx
```

## 2. `app/services/data_loader.py`

Reads the CSV, validates its columns and normalizes missing values.

```python
import pandas as pd
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parents[2] / "data" / "companies.csv"

REQUIRED_COLUMNS = [
    "company_number",
    "name",
    "old_name",
    "state",
    "incorporated",
    "status",
    "paid_up_capital_inr"
]

def load_companies():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_PATH}")

    df = pd.read_csv(
        CSV_PATH,
        dtype=str,
        keep_default_na=False
    )

    missing = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    for column in REQUIRED_COLUMNS:
        df[column] = df[column].fillna("").str.strip()

    return df[REQUIRED_COLUMNS].to_dict(orient="records")

if __name__ == "__main__":
    companies = load_companies()

    print("Total companies:", len(companies))
    print("Sample record:", companies[0] if companies else None)
```

## 3. `app/db/database.py`

SQLite database initialization, normalized search columns and indexes.

```python
import sqlite3
from pathlib import Path

from app.services.data_loader import load_companies

DB_PATH = Path(__file__).resolve().parents[2] / "data" / "companies.db"

def normalize(value):
    return "".join(
        char.lower()
        for char in str(value or "")
        if char.isalnum()
    )

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database():
    companies = load_companies()

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS companies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_number TEXT NOT NULL,
                name TEXT NOT NULL,
                old_name TEXT DEFAULT '',
                state TEXT NOT NULL,
                incorporated TEXT,
                status TEXT NOT NULL,
                paid_up_capital_inr TEXT,
                company_number_search TEXT NOT NULL,
                name_search TEXT NOT NULL,
                old_name_search TEXT NOT NULL
            )
        """)

        conn.execute("DELETE FROM companies")

        conn.executemany("""
            INSERT INTO companies (
                company_number,
                name,
                old_name,
                state,
                incorporated,
                status,
                paid_up_capital_inr,
                company_number_search,
                name_search,
                old_name_search
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, [
            (
                company["company_number"],
                company["name"],
                company["old_name"],
                company["state"],
                company["incorporated"],
                company["status"],
                company["paid_up_capital_inr"],
                normalize(company["company_number"]),
                normalize(company["name"]),
                normalize(company["old_name"])
            )
            for company in companies
        ])

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_company_number_search
            ON companies(company_number_search)
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_company_name_search
            ON companies(name_search)
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_company_old_name_search
            ON companies(old_name_search)
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_company_state_status
            ON companies(state, status)
        """)

        conn.commit()

    print(f"Imported {len(companies)} companies into SQLite.")

if __name__ == "__main__":
    initialize_database()
```

## 4. `app/services/company_search.py`

This is the main search engine.

It uses SQL to retrieve exact and substring matches, then RapidFuzz to identify typo-based candidates. It does not fetch all 600 records for every search.

```python
import sqlite3

from rapidfuzz import fuzz

from app.db.database import get_connection, normalize

FUZZY_THRESHOLD = 70
MAX_QUERY_LENGTH = 200
MAX_PAGE_SIZE = 100

def get_similarity(query, value):
    if not query or not value:
        return 0

    return max(
        fuzz.ratio(query, value),
        fuzz.partial_ratio(query, value)
    )

def get_match(query, value):
    if not value:
        return "none", 0

    if query == value:
        return "exact", 100

    if query in value:
        return "partial", get_similarity(query, value)

    if len(query) < 3:
        return "none", 0

    score = get_similarity(query, value)

    if score >= FUZZY_THRESHOLD:
        return "fuzzy", score

    return "none", score

def search_companies(
    query,
    state=None,
    status=None,
    page=1,
    page_size=25
):
    if not isinstance(query, str):
        return {
            "total": 0,
            "page": page,
            "page_size": page_size,
            "total_pages": 0,
            "results": []
        }

    if len(query) > MAX_QUERY_LENGTH:
        raise ValueError(
            f"Search query cannot exceed {MAX_QUERY_LENGTH} characters."
        )

    query = normalize(query)

    if not query:
        return {
            "total": 0,
            "page": page,
            "page_size": page_size,
            "total_pages": 0,
            "results": []
        }

    if page < 1:
        raise ValueError("Page must be at least 1.")

    if page_size < 1 or page_size > MAX_PAGE_SIZE:
        raise ValueError(
            f"Page size must be between 1 and {MAX_PAGE_SIZE}."
        )

    offset = (page - 1) * page_size

    conditions = []
    params = []

    if state:
        conditions.append("LOWER(state) = LOWER(?)")
        params.append(state.strip())

    if status:
        conditions.append("LOWER(status) = LOWER(?)")
        params.append(status.strip())

    # Exact and substring candidate retrieval.
    search_conditions = [
        "company_number_search = ?",
        "company_number_search LIKE ?",
        "name_search = ?",
        "name_search LIKE ?",
        "old_name_search = ?",
        "old_name_search LIKE ?"
    ]

    search_params = [
        query,
        f"%{query}%",
        query,
        f"%{query}%",
        query,
        f"%{query}%"
    ]

    # Fuzzy matching candidates.
    # SQLite has no native trigram index, so this scans the
    # candidate columns for typo matching.
    if len(query) >= 3:
        search_conditions.extend([
            "name_search != ''",
            "old_name_search != ''"
        ])

    conditions.append(
        "(" + " OR ".join(search_conditions) + ")"
    )

    params.extend(search_params)

    where_clause = " AND ".join(conditions)

    with get_connection() as conn:
        candidates = conn.execute(
            f"""
            SELECT *
            FROM companies
            WHERE {where_clause}
            """,
            params
        ).fetchall()

        # For typo matching, also retrieve remaining records.
        # This preserves recall but means fuzzy search still
        # evaluates the full filtered dataset.
        if len(query) >= 3:
            fuzzy_conditions = []

            fuzzy_params = []

            if state:
                fuzzy_conditions.append("LOWER(state) = LOWER(?)")
                fuzzy_params.append(state.strip())

            if status:
                fuzzy_conditions.append("LOWER(status) = LOWER(?)")
                fuzzy_params.append(status.strip())

            fuzzy_where = (
                "WHERE " + " AND ".join(fuzzy_conditions)
                if fuzzy_conditions else ""
            )

            all_filtered = conn.execute(
                f"""
                SELECT *
                FROM companies
                {fuzzy_where}
                """,
                fuzzy_params
            ).fetchall()

            candidate_ids = {row["id"] for row in candidates}

            candidates.extend(
                row for row in all_filtered
                if row["id"] not in candidate_ids
            )

    results = []

    priority = {
        "company_number_exact": 700,
        "company_number_partial": 650,
        "name_exact": 600,
        "name_partial": 550,
        "old_name_exact": 500,
        "old_name_partial": 450,
        "name_fuzzy": 400,
        "old_name_fuzzy": 350
    }

    for row in candidates:
        company = dict(row)

        number = company["company_number_search"]
        name = company["name_search"]
        old_name = company["old_name_search"]

        matches = []

        if query == number:
            matches.append(("company_number_exact", 100))

        elif query in number:
            matches.append(("company_number_partial", 100))

        current_type, current_score = get_match(query, name)

        if current_type != "none":
            matches.append((
                f"name_{current_type}",
                current_score
            ))

        old_type, old_score = get_match(query, old_name)

        if old_type != "none":
            matches.append((
                f"old_name_{old_type}",
                old_score
            ))

        if not matches:
            continue

        match_type, score = max(
            matches,
            key=lambda item: (
                priority[item[0]],
                item[1]
            )
        )

        company["match_score"] = round(score, 2)

        company["matched_on"] = (
            "company_number"
            if match_type.startswith("company_number")
            else "name"
            if match_type.startswith("name")
            else "old_name"
        )

        company["match_type"] = match_type.replace("_", " ")

        company.pop("company_number_search", None)
        company.pop("name_search", None)
        company.pop("old_name_search", None)

        company["_rank"] = (
            priority[match_type],
            score
        )

        results.append(company)

    results.sort(
        key=lambda company: (
            company["_rank"],
            company["name"].lower()
        ),
        reverse=True
    )

    total = len(results)

    paginated_results = results[offset:offset + page_size]

    for company in paginated_results:
        company.pop("_rank", None)

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": (total + page_size - 1) // page_size,
        "results": paginated_results
    }
```

**Important performance clarification:** SQLite indexes accelerate exact and substring candidate retrieval, but this version still scans the filtered dataset for fuzzy typo matching. It is appropriate for the 600-record assignment, but it is not yet an indexed fuzzy-search implementation for millions of records.

## 5. `app/api/routes/search.py`

Supports filters, pagination and input validation.

```python
from fastapi import APIRouter, HTTPException, Query

from app.services.company_search import search_companies

router = APIRouter(
    prefix="/companies",
    tags=["Companies"]
)

@router.get("/search")
def search(
    q: str = Query(..., min_length=1, max_length=200),
    state: str = Query(None),
    status: str = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(25, ge=1, le=100)
):
    try:
        return search_companies(
            query=q,
            state=state,
            status=status,
            page=page,
            page_size=page_size
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
```

## 6. `app/main.py`

FastAPI application with startup database initialization.

```python
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.search import router as search_router
from app.db.database import DB_PATH, initialize_database

@asynccontextmanager
async def lifespan(app: FastAPI):
    if not DB_PATH.exists():
        initialize_database()

    yield

app = FastAPI(
    title="FileSure Company Search API",
    description="Search companies by current name, old name and company number.",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"]
)

app.include_router(
    search_router,
    prefix="/api"
)

@app.get("/")
def home():
    return {
        "message": "FileSure Company Search API is running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
```

For deployment, replace the wildcard CORS origin with your actual Vercel frontend URL.

## 7. `tests/test_search.py`

Basic automated tests for the search service.

```python
import pytest

from app.services.company_search import (
    get_match,
    get_similarity,
    normalize
)

def test_normalize():
    assert normalize("Manthan Pvt. Ltd.") == "manthanpvtltd"

def test_exact_match():
    match_type, score = get_match("manthan", "manthan")

    assert match_type == "exact"
    assert score == 100

def test_partial_match():
    match_type, score = get_match(
        "manthan",
        "manthanindustries"
    )

    assert match_type == "partial"
    assert score >= 70

def test_typo_similarity():
    score = get_similarity("mnthan", "manthan")

    assert score >= 70

def test_empty_old_name():
    match_type, score = get_match("manthan", "")

    assert match_type == "none"
    assert score == 0

def test_short_query_does_not_fuzzy_match():
    match_type, score = get_match("ma", "manthan")

    assert match_type == "none"
    assert score == 0
```

These are unit tests for matching behavior. Add integration tests with a temporary database before deployment.

## 8. Run the backend

From the `backend` directory:

**Install dependencies:**

```bash
pip install -r requirements.txt
```

**Initialize the database:**

```bash
python -m app.db.database
```

Expected output:

```text
Imported 600 companies into SQLite.
```

**Start FastAPI:**

```bash
uvicorn app.main:app --reload
```

Open:

[FastAPI Swagger documentation](http://127.0.0.1:8000/docs)

## 9. API test examples

| Search | Example |
| --- | --- |
| Typo | `/api/companies/search?q=mnthan` |
| Current name | `/api/companies/search?q=manthan` |
| Old name | `/api/companies/search?q=chandika` |
| State filter | `/api/companies/search?q=manthan&state=Tripura` |
| Status filter | `/api/companies/search?q=manthan&status=Active` |
| Pagination | `/api/companies/search?q=manthan&page=2&page_size=25` |

---

### Final architecture decision

- Database: SQLite
- Backend: FastAPI
- Search engine: RapidFuzz
- Data processing: Pandas
- Search strategy: SQL candidate retrieval + fuzzy ranking
- Pagination: 25 results per page
- Maximum page size: 100

**One limitation to keep in mind:** The fuzzy search currently scans the filtered dataset, so it is optimized for the assignment's 600 records, not guaranteed million-record performance. That is an honest and defensible engineering decision for this problem statement.

> why only search for compnay name (new and old), status and state are there? why no cin number? incorpoated date? paidup capital?

You're right to question this. We should distinguish between **searchable fields, filter fields, and display fields**.

The assignment explicitly requires searching by company name, old name, and company number. But the other fields are important for identifying and distinguishing companies.

We should use all seven CSV columns.

## 1. How each field should be used

| CSV column | Search | Filter | Display |
| --- | --- | --- | --- |
| `company_number` |  |  |  |

Yes

| No | Yes |
| `name` | Yes | No | Yes |
| `old_name` | Yes | No | Yes |
| `state` | Optional | Yes | Yes |
| `incorporated` | Optional | Yes | Yes |
| `status` | Optional | Yes | Yes |
| `paid_up_capital_inr` | Optional | Yes | Yes |

My recommendation is to make company number, current name, and old name the primary search fields. State and status should be filters. Incorporation date and paid-up capital should help users distinguish companies, with optional filters if useful.

## 2. What should change in our backend?

### A. Company search

Search across:

- Company number
- Current name
- Old name

Company number should support exact, partial, and typo matching.

### B. Additional filters

We can extend the API to support:

```text
GET /api/companies/search
    ?q=manthan
    &state=Tripura
    &status=Active
    &incorporated_from=2010-01-01
    &incorporated_to=2025-12-31
    &min_paid_up_capital=100000
    &max_paid_up_capital=10000000
```

This requires parsing the date and capital fields into appropriate comparable values. We should preserve the original CSV values for display.

### C. Result information

Every result should return:

```json
{
  "company_number": "U12345TR2020PTC000001",
  "name": "Manthan Industries Private Limited",
  "old_name": "Manthan Enterprises",
  "state": "Tripura",
  "incorporated": "2020-05-15",
  "status": "Active",
  "paid_up_capital_inr": "5000000",
  "matched_on": "name",
  "match_score": 100
}
```

The example values are illustrative, not actual dataset records.

## 3. My recommended final search experience

**Company search**

🔍 Company name, previous name or company number...

**Filters**

| State All states | Status All statuses |
| --- | --- |
| Incorporated from DD/MM/YYYY | Incorporated to DD/MM/YYYY |

Capital range can be an optional advanced filter.

---

**Example company result**

**Manthan Industries Private Limited**

Previously known as Manthan Enterprises

Company number

**U12345TR2020PTC000001**

State

**Tripura**

Incorporated

**15 May 2020**

Paid-up capital

**₹50,00,000**

| Status | Active |
| --- | --- |

## 4. One important distinction

We shouldn't make every field part of fuzzy text matching.

For example, if someone searches `5000000`, should that be interpreted as a company number or paid-up capital? That's ambiguous.

A better approach is:

- Text search for names and company numbers.
- Dropdown filters for state and status.
- Date range filters for incorporation date.
- Numeric range filters for paid-up capital.
- All seven fields displayed where relevant.

**My recommendation:** Let's update the backend API and search service to support all seven fields before moving to the frontend. This will make the search more useful to CAs, lawyers, and business owners without making the primary search experience confusing.

> we will do this
>
>
> searchbar:--  company name (new and old) and compnay number as the PS says.  and the remaining fileds can be given as filter options. let me know what code changes to be done for these.

Agreed. This is the cleanest interpretation of the FileSure brief.

We'll keep the search bar focused on the three required identifiers:

1. Current company name
2. Previous company name
3. Company number

The remaining four fields become filters:

- State
- Status
- Incorporation date
- Paid-up capital

All seven original CSV columns will also be included in the company results.

We can achieve this with changes to **three backend files**. Your CSV and `data_loader.py` can remain unchanged.

## 1. `app/services/company_search.py`

Replace the existing file with this version.

It applies all filters in SQLite before running fuzzy matching, then ranks the results and paginates them.

```python

from rapidfuzz import fuzz

from app.db.database import get_connection, normalize

FUZZY_THRESHOLD = 70
MAX_QUERY_LENGTH = 200
MAX_PAGE_SIZE = 100

def get_similarity(query, value):
    if not query or not value:
        return 0

    return max(
        fuzz.ratio(query, value),
        fuzz.partial_ratio(query, value)
    )

def get_match(query, value):
    if not value:
        return "none", 0

    if query == value:
        return "exact", 100

    if query in value:
        return "partial", get_similarity(query, value)

    if len(query) < 3:
        return "none", 0

    score = get_similarity(query, value)

    if score >= FUZZY_THRESHOLD:
        return "fuzzy", score

    return "none", score

def search_companies(
    query,
    state=None,
    status=None,
    incorporated_from=None,
    incorporated_to=None,
    min_paid_up_capital=None,
    max_paid_up_capital=None,
    page=1,
    page_size=25
):
    if not isinstance(query, str):
        raise ValueError("Invalid search query.")

    if len(query) > MAX_QUERY_LENGTH:
        raise ValueError(
            f"Search query cannot exceed {MAX_QUERY_LENGTH} characters."
        )

    query = normalize(query)

    if not query:
        return {
            "total": 0,
            "page": page,
            "page_size": page_size,
            "total_pages": 0,
            "results": []
        }

    if page < 1:
        raise ValueError("Page must be at least 1.")

    if not 1 <= page_size <= MAX_PAGE_SIZE:
        raise ValueError(
            f"Page size must be between 1 and {MAX_PAGE_SIZE}."
        )

    if (
        incorporated_from
        and incorporated_to
        and incorporated_from > incorporated_to
    ):
        raise ValueError(
            "Incorporation start date cannot be after end date."
        )

    if (
        min_paid_up_capital is not None
        and max_paid_up_capital is not None
        and min_paid_up_capital > max_paid_up_capital
    ):
        raise ValueError(
            "Minimum capital cannot exceed maximum capital."
        )

    conditions = []
    params = []

    # State filter
    if state:
        conditions.append("LOWER(state) = LOWER(?)")
        params.append(state.strip())

    # Status filter
    if status:
        conditions.append("LOWER(status) = LOWER(?)")
        params.append(status.strip())

    # Incorporation date filters.
    # Assumes incorporated is stored in YYYY-MM-DD format.
    if incorporated_from:
        conditions.append("date(incorporated) >= date(?)")
        params.append(incorporated_from)

    if incorporated_to:
        conditions.append("date(incorporated) <= date(?)")
        params.append(incorporated_to)

    # Paid-up capital filters.
    # Handles values containing commas and the rupee symbol.
    capital_expression = """
        CAST(
            NULLIF(
                REPLACE(
                    REPLACE(
                        REPLACE(paid_up_capital_inr, ',', ''),
                        '₹', ''
                    ),
                    ' ', ''
                ),
                ''
            ) AS REAL
        )
    """

    if min_paid_up_capital is not None:
        conditions.append(
            f"{capital_expression} >= ?"
        )
        params.append(min_paid_up_capital)

    if max_paid_up_capital is not None:
        conditions.append(
            f"{capital_expression} <= ?"
        )
        params.append(max_paid_up_capital)

    where_clause = (
        "WHERE " + " AND ".join(conditions)
        if conditions else ""
    )

    # Ranking priorities.
    priority = {
        "company_number_exact": 700,
        "name_exact": 600,
        "old_name_exact": 550,
        "name_partial": 500,
        "old_name_partial": 450,
        "name_fuzzy": 400,
        "old_name_fuzzy": 350,
        "company_number_fuzzy": 300
    }

    with get_connection() as conn:
        # Retrieve records after applying filters.
        companies = conn.execute(
            f"""
            SELECT *
            FROM companies
            {where_clause}
            """,
            params
        ).fetchall()

    results = []

    for row in companies:
        company = dict(row)

        number = company["company_number_search"]
        name = company["name_search"]
        old_name = company["old_name_search"]

        matches = []

        # Company number
        if query == number:
            matches.append(("company_number_exact", 100))

        elif len(query) >= 3:
            number_score = get_similarity(query, number)

            if number_score >= FUZZY_THRESHOLD:
                matches.append(
                    ("company_number_fuzzy", number_score)
                )

        # Current company name
        current_type, current_score = get_match(query, name)

        if current_type != "none":
            matches.append(
                (f"name_{current_type}", current_score)
            )

        # Previous company name
        old_type, old_score = get_match(query, old_name)

        if old_type != "none":
            matches.append(
                (f"old_name_{old_type}", old_score)
            )

        if not matches:
            continue

        # Choose the strongest match for this company.
        match_type, score = max(
            matches,
            key=lambda item: (
                priority[item[0]],
                item[1]
            )
        )

        company["match_score"] = round(score, 2)

        if match_type.startswith("company_number"):
            company["matched_on"] = "company_number"
        elif match_type.startswith("name"):
            company["matched_on"] = "name"
        else:
            company["matched_on"] = "old_name"

        company["match_type"] = match_type.replace("_", " ")

        # Remove internal normalized columns.
        company.pop("company_number_search", None)
        company.pop("name_search", None)
        company.pop("old_name_search", None)

        company["_rank"] = (
            priority[match_type],
            score
        )

        results.append(company)

    results.sort(
        key=lambda company: (
            company["_rank"],
            company["name"].lower()
        ),
        reverse=True
    )

    total = len(results)
    offset = (page - 1) * page_size

    paginated_results = results[offset:offset + page_size]

    for company in paginated_results:
        company.pop("_rank", None)

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": (total + page_size - 1) // page_size,
        "results": paginated_results
    }
```

## 2. `app/api/routes/search.py`

This exposes all the filters as API query parameters.

```python

from datetime import date

from fastapi import APIRouter, HTTPException, Query

from app.services.company_search import search_companies

router = APIRouter(
    prefix="/companies",
    tags=["Companies"]
)

@router.get("/search")
def search(
    q: str = Query(..., min_length=1, max_length=200),

    state: str = Query(None),
    status: str = Query(None),

    incorporated_from: date = Query(None),
    incorporated_to: date = Query(None),

    min_paid_up_capital: float = Query(None, ge=0),
    max_paid_up_capital: float = Query(None, ge=0),

    page: int = Query(1, ge=1),
    page_size: int = Query(25, ge=1, le=100)
):
    try:
        return search_companies(
            query=q,
            state=state,
            status=status,
            incorporated_from=(
                incorporated_from.isoformat()
                if incorporated_from else None
            ),
            incorporated_to=(
                incorporated_to.isoformat()
                if incorporated_to else None
            ),
            min_paid_up_capital=min_paid_up_capital,
            max_paid_up_capital=max_paid_up_capital,
            page=page,
            page_size=page_size
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
```

## 3. `app/db/database.py`

**No structural changes are required** if you already have the version with these seven original columns and three normalized search columns:

- `company_number_search`
- `name_search`
- `old_name_search`

Your existing state/status index is also sufficient for this dataset.

## 4. How to test the new API

You can now combine search and filters.

| Purpose | API example |
| --- | --- |
| Search by company name | `?q=manthan` |
| Search by company number | `?q=U12345TR` |
| Search with typo | `?q=mnthan` |
| Filter by state | `?q=manthan&state=Tripura` |
| Filter by status | `?q=manthan&status=Active` |
| Filter by incorporation date | `?q=manthan&incorporated_from=2010-01-01&incorporated_to=2025-12-31` |
| Filter by capital | `?q=manthan&min_paid_up_capital=100000&max_paid_up_capital=10000000` |
| Combine filters | `?q=manthan&state=Tripura&status=Active&min_paid_up_capital=100000` |

You can also open the interactive API documentation at `<a href="http://127.0.0.1:8000/docs`" target="_blank" rel="noopener">http://127.0.0.1:8000/docs`.

## 5. Two things to verify

1. **Date format:** The incorporation filter currently assumes CSV dates are stored in `YYYY-MM-DD` format. If your CSV uses another format, we should normalize dates during ingestion before relying on date filters.
2. **Capital format:** The capital filter handles plain numbers and comma-separated amounts. Verify that the CSV doesn't contain other text such as `N/A` or `Rs.` in that column.

One more implementation note: fuzzy matching still checks all records remaining after filters. For 600 records this is fine. We are keeping the solution appropriately simple for the assignment.

**After replacing these two files, you do not need to re-import the database.** Restart FastAPI and test the combined filters.

> these are few additional changes made after this "Here is a brief summary of all changes made from **1. partial company number matching** onward:
>
>
> 1. **Partial company number matching** ([company_search.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/app/services/company_search.py#L102-L120)):
>    - Added `"company_number_partial": 650` to `priority` and switched company number matching to `get_match(query, number)` so partial CIN/number queries rank right below exact number matches.
> 2. **Active / Inactive status filtering** ([company_search.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/app/services/company_search.py#L228-L235)):
>    - Passing `status="inactive"` (case-insensitive) matches `LOWER(status) != 'active'` (`Strike Off`, `Amalgamated`, `Under Liquidation`), while specific statuses still match directly.
> 3. **Filter metadata endpoint (`GET /api/companies/filters`)** ([search.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/app/api/routes/search.py#L16-L18), [company_search.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/app/services/company_search.py#L58-L99)):
>    - Returns distinct `states`, `statuses`, `incorporated_range` (`min`/`max`), and `paid_up_capital_range` (`min`/`max`) from SQLite.
> 4. **Optional `q` for filter-only browsing** ([search.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/app/api/routes/search.py#L22-L35), [company_search.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/app/services/company_search.py#L180-L190)):
>    - Made `q` optional so users can filter by state, status, dates, or capital without typing a search query.
> 5. **Empty-result recovery hints** ([company_search.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/app/services/company_search.py#L293-L320)):
>    - Added `unfiltered_total` and `suggestions` (up to 3 closest matches with `SUGGESTION_THRESHOLD = 50` or unfiltered matches) when `total == 0`.
> 6. **Unit & API tests** ([test_search.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/tests/test_search.py#L50-L99)):
>    - Added tests for partial company number search, `status="inactive"`, date/capital filters, `get_filter_options()`, filter-only search, empty-result hints, and FastAPI `TestClient` endpoint checks."

These are important additions. They make the backend considerably closer to the actual FileSure requirements. We should treat this as the **latest implementation direction**, rather than reverting to the earlier simplified code.

Here's how all the changes fit together.

## Consolidated backend requirements

| Feature | Final expected behavior |
| --- | --- |
| Company name search | Exact, partial and fuzzy |
| Old name search | Exact, partial and fuzzy |
| Company number | Exact, partial and fuzzy |
| State | Filter using available states |
| Status | Specific status or Active/Inactive grouping |
| Incorporation date | Date range filter |
| Paid-up capital | Numeric range filter |
| Optional query | Allow browsing using filters alone |
| Filter metadata | Dynamically retrieve available filter options |
| Pagination | Return all matches across pages |
| No results | Show useful recovery suggestions |

## Three additions that are particularly valuable

**1. Active / Inactive grouping**

This is a good UX improvement. Users shouldn't need to know every possible inactive status.

For example:

- Active: `Active`
- Inactive: `Strike Off`, `Amalgamated`, `Under Liquidation`, and other non-active statuses.

We should make sure the implementation treats the actual `Active` status case-insensitively and handles blank statuses consistently.

**2. Filter metadata endpoint**

`GET /api/companies/filters` is particularly useful because the frontend won't need hardcoded states or statuses.

It can dynamically populate dropdowns and show the available incorporation and capital ranges.

**3. Empty-result recovery**

This directly addresses an explicit assessment criterion: making it clear when nothing matches and what to try next.

The suggestions should be clearly labelled as alternatives, not silently substituted for the original search.

## One thing I want to preserve

The search bar should remain independent of the filters:

- Search input is optional.
- If provided, it searches company name, old name and company number.
- If omitted, the filters browse the company database.
- All matching results remain accessible through pagination.

**Important:** I haven't seen the actual updated source files, only your summary. So I won't claim that I have verified the implementation or its edge cases.

When we consolidate the final backend, we'll incorporate all six additions and retain the original seven CSV column names.

> Edited company_search.py
> Ran verify syntax after status filter update
>
>
> Updated the status filter in [company_search.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/app/services/company_search.py#L228-L238) to handle blank/NULL statuses and whitespace consistently (`LOWER(TRIM(COALESCE(status, ''))) != 'active' AND TRIM(COALESCE(status, '')) != ''` for `"inactive"`, and `LOWER(TRIM(COALESCE(status, ''))) = ?` for exact statuses).
>
>
> All items in your consolidated backend table are in place:
> - Exact, partial, and fuzzy search across `name`, `old_name`, and `company_number`
> - Dynamic filter metadata via `GET /api/companies/filters`
> - Optional `q` so filters work independently for browsing, with pagination across all matches
> - `Active` / `Inactive` grouping plus specific CSV statuses
> - Date (`incorporated_from`, `incorporated_to`) and paid-up capital (`min_paid_up_capital`, `max_paid_up_capital`) range filters
> - Empty-result recovery via `unfiltered_total` and `suggestions` (kept separate from `results` so they are never silently substituted)
> - All 7 original CSV column names preserved
>
>
> Verified with `python -m py_compile app/services/company_search.py` (exit code `0`). Whenever you're ready, we can move on to building the frontend and UX in `src/`.

Excellent. This is now a much more complete backend implementation.

The status-filter correction is especially useful because blank or NULL statuses should not accidentally be classified as inactive.

### Final backend checklist

| **Search functionality** | Implemented |
| --- | --- |

- Exact, partial and fuzzy matching
- Current name, old name and company number
- Correct match ranking

---

| **Filters** | Implemented |
| --- | --- |

- Dynamic state and status options
- Active / Inactive grouping
- Incorporation date range
- Paid-up capital range

---

| **API and usability** | Implemented |
| --- | --- |

- Optional search query
- Pagination
- Empty-result suggestions
- Filter metadata endpoint

---

| **Validation** | Syntax verified |
| --- | --- |

- Python compilation passed
- Full behavioral testing still worth checking

One distinction: `py_compile` verifies syntax, not whether every search and filter behaves correctly. Before deployment, run the complete pytest suite and manually verify the API endpoints.

### My suggestion for the next phase

Let's move to the frontend now, but first establish the API contract so React and FastAPI remain consistent.

The frontend should consume:

- `GET /api/companies/search`
- `GET /api/companies/filters`

And support search, filters, pagination, loading states, empty states and error handling.

**The backend architecture is settled. Let's focus on making the actual FileSure experience polished, intuitive and production-looking.**

> step by step for front end modules

Let's build the frontend module by module. We'll use your existing **React + Vite + Tailwind CSS** setup.

Rather than generating the entire frontend at once, we'll build, run and verify each module before moving forward.

## Frontend development roadmap

1. **Project setup and cleanup**
   Verify Vite, React, Tailwind and dependencies. Clean the starter files.
2. **Global styling**
   Define typography, colors, spacing, responsive behavior and design tokens.
3. **API service**
   Connect React to FastAPI. Handle search requests, filters, pagination and errors.
4. **Header and page layout**
   Build the FileSure branding, navigation and page structure.
5. **Search bar**
   Search current company names, previous names and company numbers. Include loading and clear actions.
6. **Filter panel**
   Dynamic state and status options, incorporation date range and paid-up capital range.
7. **Company result cards**
   Display all seven company fields, match information and relevant visual distinctions.
8. **Pagination**
   Navigate through all matching results.
9. **Empty, error and loading states**
   Helpful suggestions, retry actions and clear feedback.
10. **Responsive polish**
    Test mobile, tablet and desktop layouts.

## Our design direction

![How to navigate Firmable](https://images.openai.com/static-rsc-4/ovzBfRY3dfk1tVkyvYsbdw2r1VnBvKinz5LSA8FN2Afi2TaNykgGgzfqoIfV92Q-EjBaKUlc3xT4kaeZFVDIyc-BO3TEwucuEBeJrxvMGJH0-hXW7pV3qezSWNyQzkmucjMMGUl0xmrqQhI-0QVpOCAjFsFlaQooAb-HNAbIc3FG-Y9SDy1G4X27pgXDvPel?purpose=fullsize) ![Sprouts.ai Reviews 2026: Details, Pricing, & Features | G2](https://images.openai.com/static-rsc-4/Jid0jJVJZ5kISOr9DbAK4LX7Mv-Bu0WrN3IlyEPXRMFW_a4oaM0LkWqs3j8PfAWR4NPsiaxr7EEPxb9xkjFTDLsUORLf68EJ40jQlcAHX7tJfW_lcFO8wqY-eyvHm_aIs5EyVlym6Fh-Uo1HjBTV62hfzKy9lo80rOfsciWjDuTAAPKxoYURg8VTzW0cviOt?purpose=fullsize) ![FedBizConnect - FedBizConnect](https://images.openai.com/static-rsc-4/688w0TqMqpDYszG4RHxM8UV19LsK7RB06oVTdUfzvqHrvp2it3slgx4NU-Wxm4R2bqwT9Ve_DGCtg2tMAmjPyRoC2FuDhqSRtypna0brzz6b5_X9S5d2E7-cHTbhmp1QwU5P-1lmxSHiktf_5O5O_nijS3tRMx2v8RvMA8M3rskd9EN0oQWvd-87kvtu0HSC?purpose=fullsize) ![Cold Email Tool UI/UX :: Behance](https://images.openai.com/static-rsc-4/I4OTxrpl1r9Uy-iSXABRvod5SwWLExkTm2fbke739JPktgg0de6NZEyqZBMmJWYU5sPWF0TTdBhKXzYMXQQVzV3rxlLDVTY6aYXyp3BMvqzF4aYVtl7nLso9kTaDK3zg0ulpBBnRdrsn3OJ-MAqxCvc__4E48eUduu8CtisHFJ7Nz3E6k-JKFqbD9eEWN8DX?purpose=fullsize) ![Gain.pro Cost & Reviews - Capterra Australia 2026](https://images.openai.com/static-rsc-4/odzdbif0utzy7FxwtPstJ1uSL-seUEjdOiCbKt_dzPUHMBt_mMilYT6VJRRX7-n0Rx_HvJeZh_xunUEGUFuz9RII46pW3VguZitizl0v3Bw2aC7-LrHdR2sftQ5ZpyKgRe-y0JHdlP6OgZxfL7C1a9YmOEoFSWy0KbEvUld-xJbimQV_zmndfPpz_BE61kzt?purpose=fullsize) ![Use your customer lists in search with Crunchbase Business – Crunchbase | Knowledge Center](https://images.openai.com/static-rsc-4/UUSafY83W4qKCzQPT38QpYBgn2ghhU4Ka-uDoc7tDXec3N_xFcDIqLw0Qi2izW6GAGhCkZtkliGDuClV1wHysMLSY6Nj97o-_FEwJeLKXr8g5lufLXGBnHaMSsbaCbP4E08mWUi_2nyqZIq1Gv_mqHzLMxqtHPoXeFfc6BmvMuRndXaJAEzersFoifOochkN?purpose=fullsize) ![Meeting AI: Automate Sales Prep & Research](https://images.openai.com/static-rsc-4/0eeoK94k6MaILjIlm6Ixa5YAh6j0Opobce8EFvnKPIg7--QC_vPYYl25HyAC6CSbiw8MjtuQPz7UIGfAAAaMoZkUcfuTHVspT5DvefFEEBt8ztBODGpjxzsahUnmfcyvOAtRzySUwAK5qRxx7bC_kUN2LKYQMEABgcjA0P3G5kAgkM1lv-Vv51WbfXfrN-a6?purpose=fullsize) ![Dealroom Pricing, Reviews & Features - Capterra New Zealand 2026](https://images.openai.com/static-rsc-4/kJOwvk0jtM5MsKPwrV8igXHNwjdInQIVTuBGwIpVXdN90A_fuTalcqZWBmPYJ6h5A8FDIgmWPDb4wStPfDwe8rAn-lDTefZD5gUTeWePRnptP5K7dBAdhw_tb-4P2xi-6S8IwKRaIHEt8boPMW-xRkTTGW70uuvTPG0k5mEb6YZyFj_tBuLDmtWnig3WFMQY?purpose=fullsize) ![Bluebirds](https://images.openai.com/static-rsc-4/6-dLEPXif9d92KOrPwQ6dTVCfpDQGCzpm8KJRU288L1UxwKqd9vQmGU8E93C6CGPV1V7KxRGytRUl5WTp-6cNTIMAYQwTbfkcc4GGm5_3f5I0ygbiJZvzqFL3RAUH0XzAPx6flWjNbE90LYpPdeapfPmDNMZwOsbtGWNFCqZ1aWbGlLbp0ChmHtLEQLMWG4I?purpose=fullsize) ![Simplifying your identity verification process with Mono Lookup](https://images.openai.com/static-rsc-4/8ik3UTkhbbbvuT9bT-OosTiObWAWDMBG6tqZn5J0X_Y1NwmduUBKqLHqUoppXmaeUAGWGk503XeTRRQSqMZaiW8bI8mj6ACF1e9I3iq4dL9FYEfKkqvo9b9ZkEbDm8PJF08d6b2jaSRJYooCXTatNy9iKDoZhje1LODCWt3HR1fXqdD6P1MO_jfV3cGhGYlN?purpose=fullsize) ![Redrob AI | LLMs for the next billion users.](https://images.openai.com/static-rsc-4/cDeBXYqF8g_ar93Lmi8LhjJZTdcNcu8gDkSKQowlAXnJDlz1BgSZjHJhwX9UxCZVHI5wt5GBQ1DZDbnjFh64uwogtwvRGPCiQEoz0cuIZbdZ0Plc5LUhB6kpetaxakbiW3Km8cRhJkw-mWx4en18iM-eGD9RIF1Dz5JjREdSn6Moz6cwodIGgfD7IaJKW3GY?purpose=fullsize) ![Township of Esquimalt | Upanup](https://images.openai.com/static-rsc-4/SAOky4pMW4rdwFFZFR5ZmwLOZHw0QnWPOOVONDxv0aOSTcfiWOBqSXnkDeRyePLZejmruRafd2T6Jji9CknJTCI48tHSUGvs1CjAHSkev0jvwgjzMlizIsUuJCcsmmMksRfmu1unRPlVO0nFiijNIPU_7xfpNWQ_mC3y2ZYZ_b0817_KFRy3IQ_zMjRvac6D?purpose=fullsize) ![Searching throughout modules](https://images.openai.com/static-rsc-4/sGglawdpI7Ls4amFcHviApGk_DqSNG_mLT296simhVwhXTqHSEY3iJxcaViCiMDTVx6u8Mk9WmSNil5DC6KtBUHuuMybccMUQuZOzJJbQVe3gNT82srhDdHAhRA-SwwtWrFYVoywcHCSpZCxjaJ7VvwEOPTK7jWPYDdGulCVH5-A64r9P4jY4hwAzLaabOaZ?purpose=fullsize) ![Grata as an Industry Expert](https://images.openai.com/static-rsc-4/AqUID2DsNtEkfn7MkjMPlqr_uGAXIisdX8k1RGUrxcArIqjaloRX2ErfcxOQ_LFDaKg92ORtcws5iivfO67_ETDCIPasOjW3V_OWM6VxnZoYWTcWPBxbXqIaQqkvA14m6GqaY9CMmz9E0fYpC84_W3zYiHPwD_aC-8PVomFkPnI5o5iwKALYRZQh9R_zhWCF?purpose=fullsize)

- Off-white background with deep navy typography.
- Muted blue accents.
- Clean search bar with subtle borders.
- Filters in a compact sidebar on desktop and collapsible panel on mobile.
- Company results in readable cards.
- Inter font and consistent spacing.
- Minimal animations, no unnecessary visual clutter.

## Module 1: Project setup

First, open your project in VS Code and navigate to the frontend root:

```powershell
cd filesure-company-search
```

Run:

```bash
npm install
npm run dev
```

Check that the default Vite page opens successfully.

Then run:

```bash
npm list react vite tailwindcss
```

I want to verify your installed versions before giving you the styling setup because Tailwind CSS v3 and v4 have different configuration approaches.

**Send me the output of that command.** We'll start Module 1 with your actual setup, rather than giving you configuration that might conflict with your existing project.

> Ran check Node.js and npm versions
>
>
> Checking the Node.js and npm setup before outlining the remaining frontend tasks.
>
>
> Node.js (`v22.9.0`) and npm (`10.8.3`) are ready, and `src/components`, `src/hooks`, and `src/services` are currently empty.
>
>
> Here are the remaining tasks to complete the frontend, UX, and deployment:
>
>
> ### 1. Frontend Setup
> - Initialize **Vite + React** in the workspace root (using your existing `src/components`, `src/hooks`, `src/services` folders).
> - Configure `VITE_API_BASE_URL` (defaulting to `http://127.0.0.1:8000` for local dev).
>
>
> ### 2. API Layer & State Hooks (`src/services/`, `src/hooks/`)
> - **API client:** `fetchFilterOptions()` (`GET /api/companies/filters`) and `searchCompanies(params)` (`GET /api/companies/search`) with `AbortController` to cancel stale in-flight requests.
> - **Hooks:** Debounced search input, loading/error handling, pagination state, and optional URL query-param sync.
>
>
> ### 3. UI & UX Components (`src/components/`)
> - **Search Bar & Quick Examples:**
>   - Clean, self-explanatory search input (no instructions needed) with a clear (`×`) button.
>   - Inline guard/message for **very long input** (> 200 chars).
>   - Clickable example chips for first-time users (e.g., company name, old name, CIN/company number, and a misspelled query).
> - **Filter Controls (Dynamic from `/api/companies/filters`):**
>   - **State** dropdown
>   - **Status** selector (`All`, `Active`, `Inactive`, plus `Strike Off`, `Amalgamated`, `Under Liquidation`)
>   - **Incorporation Date** range (`from` / `to`)
>   - **Paid-up Capital (INR)** range (`min` / `max`)
>   - Active filter chips + "Clear filters" action (collapsible on mobile).
> - **Result Cards (Disambiguating Similar Companies):**
>   - `name` + colour-coded `status` badge
>   - `company_number` in monospace (with copy button)
>   - `old_name` (*"Formerly: ..."*) highlighted when `matched_on === "old_name"`
>   - `state`, formatted `incorporated` date, and formatted `paid_up_capital_inr` (₹ / Lakhs / Crores)
>   - Subtle match badge (`Matched on Name / Old Name / Company Number` + exact/partial/fuzzy).
> - **Empty, Error & No-Match States:**
>   - **Empty input (initial state):** Clean prompt with sample queries.
>   - **Nothing matches (`total === 0`):** Clear message + actionable next steps using `unfiltered_total` (*"0 matches in Kerala — 2 matches found if you clear filters"* + one-click reset) and clickable `suggestions` (*"Did you mean:"*).
> - **Pagination:** Result count summary + page controls.
>
>
> ### 4. Responsive Polish & Deployment
> - Verify layout, typography, spacing, and contrast on **mobile (375px)** and **laptop (1280px+)**.
> - Deploy the backend (e.g. Render / Railway / Fly.io) and frontend (Vercel / Netlify / GitHub Pages) and test the live URL end-to-end.
>
>
> Would you like me to start by scaffolding the Vite + React frontend and building the API service + UI?

Yes. Let's proceed with this plan, but we'll build it in small, verifiable modules.

Your Node.js and npm versions are ready. We'll use the existing folders rather than recreate the project.

## Module 1: Verify and configure Vite + React

First, from the project root, run:

```powershell
npm list react react-dom vite tailwindcss
```

Also check whether these files exist:

```text
package.json
vite.config.js
index.html
src/main.jsx
src/App.jsx
src/index.css
```

### Target frontend structure

```text
src/
├── components/
│   ├── Header.jsx
│   ├── SearchBar.jsx
│   ├── FilterPanel.jsx
│   ├── CompanyCard.jsx
│   ├── ResultsList.jsx
│   ├── Pagination.jsx
│   ├── EmptyState.jsx
│   └── LoadingState.jsx
│
├── hooks/
│   ├── useCompanySearch.js
│   └── useDebounce.js
│
├── services/
│   └── companyApi.js
│
├── App.jsx
├── main.jsx
└── index.css
```

We'll build in this order:

1. Vite and styling configuration.
2. API service and request cancellation.
3. Search and debounce hooks.
4. Search bar.
5. Dynamic filter panel.
6. Company cards and results.
7. Pagination and empty states.
8. Final responsive polish.

**One important design decision:** Search should work both when the user presses Enter and when they pause typing. We'll debounce requests, cancel stale requests, and reset pagination whenever the search or filters change.

We'll also preserve your backend's `suggestions` and `unfiltered_total` response fields.

Send me the output of `npm list react react-dom vite tailwindcss` first. I'll then give you the exact configuration files for your installed versions, without introducing unnecessary dependencies.

> Here is the current completion status of your FileSure Company Search project:
>
>
> ### 1. Done
> - **Repository & Tooling:**
>   - Organized into [backend/](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend) and [frontend/](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/frontend), with [.gitignore](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/.gitignore) at the root.
> - **Database & Data (`backend/`):**
>   - SQLite finalised ([database.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/app/db/database.py)); [companies.db](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/data/companies.db) populated with all **600** records from [companies.csv](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/data/companies.csv) plus normalized search columns and indexes.
> - **Backend API (`backend/`):**
>   - `GET /api/companies/search` ([search.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/app/api/routes/search.py), [company_search.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/app/services/company_search.py)): exact, partial, and fuzzy search over `name`, `old_name`, and `company_number`; optional `q` for filter-only browsing; `state`, `status` (including `Active` and `Inactive` grouping), `incorporated_from`/`to`, `min`/`max_paid_up_capital`, pagination, and empty-result recovery (`unfiltered_total` + `suggestions`).
>   - `GET /api/companies/filters`: returns dynamic `states`, `statuses`, `incorporated_range`, and `paid_up_capital_range`.
>   - Unit & API tests written in [test_search.py](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/backend/tests/test_search.py).
> - **Frontend & UX (`frontend/`):**
>   - Vite + React configured ([package.json](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/frontend/package.json), [vite.config.js](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/frontend/vite.config.js)).
>   - API service, search hook, search bar, responsive filters, disambiguated company cards, empty/no-match/error/long-input states, and pagination built in [frontend/src/](file:///c:/Users/debun/OneDrive%20-%20iitr.ac.in/Desktop/filesure/frontend/src).
>   - `npm run build` verified (`dist/` built in `709ms`, exit code `0`).
>
>
> ---
>
>
> ### 2. Remaining
> 1. **Run backend tests in your Python environment** (not yet executed here because `rapidfuzz`/`pytest` aren't installed in the global Python 3.10 interpreter):
>    - `cd backend && pip install -r requirements.txt && python -m pytest`
> 2. **End-to-end local UI verification** (desktop + mobile viewport check):
>    - Run `uvicorn app.main:app --reload` in `backend/` and `npm run dev` in `frontend/`.
> 3. **Commit the new frontend files** to `main` on GitHub (`git add frontend && git commit && git push`).
> 4. **Deploy online on a free host** (e.g., backend on Render/Railway/Fly.io + frontend on Vercel/Netlify/GitHub Pages with `VITE_API_BASE_URL` set) and verify the live URL.

This is a solid milestone. Your project has moved from backend development to the final verification and deployment stage.

I would **not add more features right now**. The priority is making sure everything works reliably end to end.

## Final execution plan

1. **Backend testing**

   From the `backend` directory:

   ```powershell
   pip install -r requirements.txt
   python -m pytest -v
   ```

   Fix any failing tests before proceeding.
2. **Local integration testing**

   Start the backend:

   ```powershell
   uvicorn app.main:app --reload
   ```

   Start the frontend in another terminal:

   ```powershell
   npm run dev
   ```

   Verify search, filters, suggestions, pagination and API errors.
3. **UI verification**

   Test at:

   - Mobile: 375px
   - Tablet: 768px
   - Desktop: 1280px+

   Pay particular attention to filter usability, long company names and result cards.
4. **GitHub**
   Commit the frontend and backend changes and push the complete project to a public repository.
5. **Deployment**
   Deploy FastAPI and SQLite with persistent database storage, then deploy React on Vercel.
   Configure `VITE_API_BASE_URL` with the deployed backend URL.
6. **Submission**
   Prepare the live link, GitHub repository, genuine AI chat exports and a demo video under five minutes.

## One thing I would verify before deployment

Your backend uses SQLite. Make sure the deployed hosting environment provides persistent storage and that the database initialization process doesn't overwrite your populated database on every restart.

Also, configure CORS to allow your actual frontend domain rather than every origin.

## Let's start with testing

Run:

```powershell
cd backend
python -m pytest -v
```

Share the output, especially any failures.

We'll fix those first, then move to end-to-end testing. No need to disturb the frontend that has already built successfully.

> PS C:\Users\debun\OneDrive - iitr.ac.in\Desktop\filesure\backend> pip install -r requirements.txt
> >> python -m pytest -v
> Requirement already satisfied: fastapi in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from -r requirements.txt (line 1)) (0.162.5)
> Requirement already satisfied: uvicorn[standard] in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from -r requirements.txt (line 2)) (0.54.0)
> Requirement already satisfied: pandas in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from -r requirements.txt (line 3)) (2.3.3)
> Requirement already satisfied: rapidfuzz in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from -r requirements.txt (line 4)) (3.14.5)
> Requirement already satisfied: pytest in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from -r requirements.txt (line 5)) (9.2.0)
> Requirement already satisfied: httpx in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from -r requirements.txt (line 6)) (0.29.0)
> Requirement already satisfied: typing-inspection>=0.4.2 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from fastapi->-r requirements.txt (line 1)) (0.4.5)
> Requirement already satisfied: typing-extensions>=4.8.0 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from fastapi->-r requirements.txt (line 1)) (4.16.0)
> Requirement already satisfied: pydantic>=2.9.0 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from fastapi->-r requirements.txt (line 1)) (2.14.4)
> Requirement already satisfied: annotated-doc>=0.0.2 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from fastapi->-r requirements.txt (line 1)) (0.0.6)
> Requirement already satisfied: starlette>=0.46.0 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from fastapi->-r requirements.txt (line 1)) (1.7.0)
> Requirement already satisfied: anyio>=4.1.0 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from fastapi->-r requirements.txt (line 1)) (4.16.0)
> Requirement already satisfied: opentelemetry-api>=1.44.0 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from fastapi->-r requirements.txt (line 1)) (1.46.2)
> Requirement already satisfied: click>=7.0 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from uvicorn[standard]->-r requirements.txt (line 2)) (8.5.1)
> Requirement already satisfied: h11>=0.8 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from uvicorn[standard]->-r requirements.txt (line 2)) (0.16.0)
> Requirement already satisfied: pyyaml>=5.1 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from uvicorn[standard]->-r requirements.txt (line 2)) (6.0.5)
> Requirement already satisfied: websockets>=13.0 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from uvicorn[standard]->-r requirements.txt (line 2)) (16.1.1)
> Requirement already satisfied: httptools>=0.8.0 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from uvicorn[standard]->-r requirements.txt (line 2)) (0.9.0)
> Requirement already satisfied: python-dotenv>=0.13 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from uvicorn[standard]->-r requirements.txt (line 2)) (1.2.5)
> Requirement already satisfied: watchfiles>=0.20 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from uvicorn[standard]->-r requirements.txt (line 2)) (1.3.0)
> Requirement already satisfied: python-dateutil>=2.8.2 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pandas->-r requirements.txt (line 3)) (3.0.0)
> Requirement already satisfied: tzdata>=2022.7 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pandas->-r requirements.txt (line 3)) (2026.6)
> Requirement already satisfied: pytz>=2020.1 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pandas->-r requirements.txt (line 3)) (2026.6)
> Requirement already satisfied: numpy>=1.22.4 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pandas->-r requirements.txt (line 3)) (2.2.6)
> Requirement already satisfied: pluggy<2,>=1.6 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pytest->-r requirements.txt (line 5)) (1.7.0)
> Requirement already satisfied: colorama>=0.4 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pytest->-r requirements.txt (line 5)) (0.4.6)
> Requirement already satisfied: exceptiongroup>=1 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pytest->-r requirements.txt (line 5)) (1.3.2)
> Requirement already satisfied: packaging>=24 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pytest->-r requirements.txt (line 5)) (26.4)
> Requirement already satisfied: tomli>=2 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pytest->-r requirements.txt (line 5)) (2.5.0)
> Requirement already satisfied: iniconfig>=2 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pytest->-r requirements.txt (line 5)) (2.3.1)
> Requirement already satisfied: pygments>=2.15 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pytest->-r requirements.txt (line 5)) (2.21.1)
> Requirement already satisfied: certifi in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from httpx->-r requirements.txt (line 6)) (2026.11.20)
> Requirement already satisfied: httpcore==1.* in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from httpx->-r requirements.txt (line 6)) (1.0.9)
> Requirement already satisfied: idna in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from httpx->-r requirements.txt (line 6)) (3.22)
> Requirement already satisfied: pydantic-core==2.50.5 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pydantic>=2.9.0->fastapi->-r requirements.txt (line 1)) (2.50.5)
> Requirement already satisfied: annotated-types>=0.6.0 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from pydantic>=2.9.0->fastapi->-r requirements.txt (line 1)) (0.8.0)
> Requirement already satisfied: six>=1.6 in c:\users\debun\onedrive - iitr.ac.in\desktop\filesure\backend\venv\lib\site-packages (from python-dateutil>=2.8.2->pandas->-r requirements.txt (line 3)) (1.17.0)
>
>
> [notice] A new release of pip is available: 23.0.1 -> 26.3.1
> [notice] To update, run: python.exe -m pip install --upgrade pip
> ============================================= test session starts =============================================
> platform win32 -- Python 3.10.11, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\debun\OneDrive - iitr.ac.in\Desktop\filesure\backend\venv\Scripts\python.exe
> cachedir: .pytest_cache
> rootdir: C:\Users\debun\OneDrive - iitr.ac.in\Desktop\filesure\backend
> plugins: anyio-4.16.0
> collected 11 items
>
>
> tests/test_search.py::test_normalize PASSED                                                              [  9%]
> tests/test_search.py::test_exact_match PASSED                                                            [ 18%]
> tests/test_search.py::test_partial_match PASSED                                                          [ 27%]
> tests/test_search.py::test_typo_similarity PASSED                                                        [ 36%]
> tests/test_search.py::test_empty_old_name PASSED                                                         [ 45%]
> tests/test_search.py::test_short_query_does_not_fuzzy_match FAILED                                       [ 54%]
> tests/test_search.py::test_search_by_company_number_and_filters PASSED                                   [ 63%]
> tests/test_search.py::test_search_by_old_name_with_typo_and_date_capital_filters PASSED                  [ 72%]
> tests/test_search.py::test_filter_options_and_filter_only_search PASSED                                  [ 81%]
> tests/test_search.py::test_empty_result_hints FAILED                                                     [ 90%]
> tests/test_search.py::test_api_endpoints PASSED                                                          [100%]
>
>
> ================================================== FAILURES ===================================================
> ____________________________________ test_short_query_does_not_fuzzy_match ____________________________________
>
>
> def test_short_query_does_not_fuzzy_match():
>         match_type, score = get_match("ma", "manthan")
>
>
> >       assert match_type == "none"
> E       AssertionError: assert 'partial' == 'none'
> E
> E         - none
> E         + partial
>
>
> tests\test_search.py:52: AssertionError
> ___________________________________________ test_empty_result_hints ___________________________________________
>
>
> def test_empty_result_hints():
>         res = search_companies(query="U63241UP2023PTC100000", state="Kerala")
> >       assert res["total"] == 0
> E       assert 1 == 0
>
>
> tests\test_search.py:91: AssertionError
> ============================================== warnings summary ===============================================
> venv\lib\site-packages\fastapi\telemetry\_api.py:10
>   C:\Users\debun\OneDrive - iitr.ac.in\Desktop\filesure\backend\venv\lib\site-packages\fastapi\telemetry\_api.py:10: DeprecationWarning: The opentelemetry._logs module is deprecated since version 1.46.0 and will be removed in a future release. Use opentelemetry.logs instead.
>     from opentelemetry._logs import Logger, LoggerProvider, SeverityNumber
>
>
> venv\lib\site-packages\fastapi\testclient.py:1
>   C:\Users\debun\OneDrive - iitr.ac.in\Desktop\filesure\backend\venv\lib\site-packages\fastapi\testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
>     from starlette.testclient import TestClient as TestClient  # noqa
>
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================================== short test summary info ===========================================
> FAILED tests/test_search.py::test_short_query_does_not_fuzzy_match - AssertionError: assert 'partial' == 'none'
> FAILED tests/test_search.py::test_empty_result_hints - assert 1 == 0
> =================================== 2 failed, 9 passed, 2 warnings in 4.37s ===================================
> (venv) PS C:\Users\debun\OneDrive - iitr.ac.in\Desktop\filesure\backend> uvicorn app.main:app --reload
> INFO:     Will watch for changes in these directories: ['C:\\Users\\debun\\OneDrive - iitr.ac.in\\Desktop\\filesure\\backend']
> INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
> INFO:     Started reloader process [22652] using WatchFiles
> INFO:     Started server process [15364]
> INFO:     Waiting for application startup.
> INFO:     Application startup complete.

Good news: **9 out of 11 tests passed**, and FastAPI started successfully. Your environment and dependencies are working.

Both failures are worth fixing, but they point to different issues.

## 1. Short query matching

Failed

`test_short_query_does_not_fuzzy_match`

Your test expects `ma` not to match `manthan`, but the current `get_match()` checks substring matching before checking query length.

So `ma` is classified as a partial match.

**Fix:** Put the short-query check before substring matching.

In `company_search.py`, replace `get_match()` with:

```python
def get_match(query, value):
    if not value:
        return "none", 0

    if query == value:
        return "exact", 100

    # Prevent unreliable partial and fuzzy matches
    # for very short queries.
    if len(query) < 3:
        return "none", 0

    if query in value:
        return "partial", get_similarity(query, value)

    score = get_similarity(query, value)

    if score >= FUZZY_THRESHOLD:
        return "fuzzy", score

    return "none", score
```

This preserves exact matching for short inputs while preventing weak partial and fuzzy matches.

## 2. Empty-result recovery

Failed

`test_empty_result_hints`

The test runs:

```python
res = search_companies(
    query="U63241UP2023PTC100000",
    state="Kerala"
)
```

It expects zero results, but gets one.

There are two possibilities:

- The company number actually belongs to a company in Kerala in your CSV.
- The state filter isn't being applied correctly in the search service.

Let's establish which one before changing the code.

**Run this command from your backend directory:**

```powershell
python -c "import sqlite3; c=sqlite3.connect('data/companies.db'); print(c.execute(\"SELECT company_number, name, state, status FROM companies WHERE company_number_search = 'u63241up2023ptc100000'\").fetchall())"
```

This checks the actual database record.

If it returns a Kerala company, the test assumption is wrong and we should correct the test.

If it returns a company from another state, we need to fix the state-filter logic.

## 3. What about the warnings?

You also have two deprecation warnings:

- FastAPI telemetry dependency warning.
- Starlette warning about `httpx` and `TestClient`.

Neither caused these test failures. We can address dependency compatibility separately.

## Next step

1. Apply the `get_match()` fix.
2. Run the SQL command above.
3. Share its output.

Then run:

```powershell
python -m pytest -v
```

Let's get all 11 tests passing without weakening the search behavior or changing a correct test just to make it pass.

> front end is working now correctly all done

LET'S GO! 🚀

The frontend is working, the backend is running, and the core search experience is built.

That's a significant milestone for FileSure.

Before we call the project complete, there's just one thing I wouldn't overlook: **the two failing backend tests**. The frontend working doesn't necessarily mean those edge cases are correct.

### Final stretch

- Resolve the 2 failing tests.
- Verify all search and filter combinations.
- Test mobile and desktop.
- Push the complete project to a public GitHub repository.
- Deploy frontend and backend.
- Record the 5-minute demo.
- Export genuine AI conversations and add them to `ai-chats/`.

And remember, the evaluation gives **35 points to AI steering**. Documenting your reasoning, iterations, mistakes and improvements matters.

You've put together a proper full-stack project, not just a search box connected to a CSV.

Let's get it over the finish line. 🔥

> a major issue:- if i search manthan with the company name "manthan" and intend to search for a compnay that has old name manthan but it shows such companies at last after 30 companies with new name manthan, how to solve these ux issue

This is a genuine UX issue. The problem is that **the ranking logic is treating current-name matches as more important than historical-name matches, even when the historical match is exact.**

For example, searching `manthan`:

- Company A: Current name = Manthan Industries
- Company B: Current name = ABC Technologies, Old name = Manthan

Company B is an exact old-name match. It should not be buried below 30 companies whose current names merely contain Manthan.

I'd solve this at two levels.

## 1. Fix the backend ranking

Use this ranking hierarchy:

| Priority | Match type |
| --- | --- |
| 1 | Exact company number |
| 2 | Exact current name |
| 3 | Exact old name |
| 4 | Partial current name |
| 5 | Partial old name |
| 6 | Fuzzy current name |
| 7 | Fuzzy old name |

In `company_search.py`, update your priority dictionary:

```python
priority = {
    "company_number_exact": 700,
    "company_number_partial": 650,

    "name_exact": 600,
    "old_name_exact": 550,

    "name_partial": 500,
    "old_name_partial": 450,

    "name_fuzzy": 400,
    "old_name_fuzzy": 350,

    "company_number_fuzzy": 300
}
```

This ensures an exact old-name match appears before partial current-name matches.

An exact current-name match still gets the highest name priority.

## 2. Improve the frontend results presentation

I would go one step further.

Instead of showing one long list of 30+ results, visually distinguish the two types of matches.

### Search results

Results for "manthan" · 34 companies found

| **Current name matches** | 30 results |
| --- | --- |

**Manthan Industries Private Limited**

Exact current name

Company number: U12345TR2020PTC000001

Tripura · Active

---

| **Former name matches** | 4 results |
| --- | --- |

**ABC Technologies Private Limited**

Exact former name match

Formerly known as Manthan

Company number: U12345TR2020PTC000002

Maharashtra · Active

This way, historical matches are immediately visible instead of being hidden on another page.

## 3. Add a test for this exact problem

In your backend tests, add a regression test using a query that has:

- At least one exact old-name match.
- Several partial current-name matches.

Verify that the exact old-name match ranks ahead of those partial current-name matches.

This prevents the issue from returning after future ranking changes.

**My recommendation:** Implement both changes. Fix the ranking first, then visually separate current-name and former-name matches in React.

The important UX principle is that someone searching a company's previous name should be able to discover it without scrolling through dozens of unrelated current-name matches.

> what about adding a sorting option by old name/new name

That's actually a very good UX solution. It gives users control instead of relying entirely on our ranking algorithm.

I'd add a **"Match type" sorting/filtering control** near the search results.

### Suggested UI

**Search results**

34 companies found for "manthan"

---

**Show matches**

Showing current-name and former-name matches, ranked by relevance.

### Backend change

Your existing API already returns `matched_on`, so we don't need to change the database.

Add an optional parameter to `search_companies()`:

```python
match_type=None
```

Then, after identifying each company's best match, filter the results:

```python
if match_type and company["matched_on"] != match_type:
    continue
```

Accept three values:

- `all`
- `name`
- `old_name`

Add the same parameter to `search.py` and validate it using FastAPI.

### API examples

```text
/api/companies/search?q=manthan&match_type=all

/api/companies/search?q=manthan&match_type=name

/api/companies/search?q=manthan&match_type=old_name
```

### One important distinction

I'd call this **"Show matches"** rather than "Sort by".

Because these options actually filter the results, rather than merely changing their order.

My preferred design:

- Default: All matches
- Current name: Companies currently registered under that name
- Former name: Companies previously registered under that name

This directly solves the discoverability problem while preserving the relevance ranking.

> if the search name is empty, shall we show all company or just a error message that do any search?

I'd recommend **showing a helpful initial state instead of displaying all 600 companies or an error message.**

Showing all companies immediately creates unnecessary clutter and makes the page feel overwhelming.

### Recommended UX

🔍

**Find a company**

Search by company name, previous name or company number to discover company details.

**Try searching for**

Manthan Former company name Company number Mnthan

---

**Or explore using filters**

Select a state, status, incorporation date or capital range to browse matching companies.

### Important behavior

| User action | What should happen |
| --- | --- |
| Empty search, no filters | Show initial search prompt |
| Empty search, filters applied | Show companies matching filters |
| Search entered | Show search results |
| Search returns nothing | Show no-results message and suggestions |
| Search cleared, filters remain | Show filtered company results |

**One recommendation:** Don't show an error for an empty search. It's not an error. It's simply the initial state.

This also makes the interface more welcoming to first-time users and aligns with FileSure's requirement that the page should be understandable without instructions.

> now prepare a polished readme for the project.
>
>
> 3line intro
> solution and architteture used
> setup instructions
> any other info

Here's a polished, GitHub-ready README. I've kept it professional and technical without making exaggerated scalability claims.

# FileSure | Company Search

A smart company search application that helps users find registered companies even when they search using incomplete names, previous company names, or spelling mistakes.
Built over a dataset of 600 fictional companies, the application combines fuzzy matching, intelligent ranking, and structured filtering to improve company discovery.
Designed with a clean, responsive interface for professionals such as Chartered Accountants, lawyers, and business owners.

---

## Overview

Finding a company using its exact registered name can be difficult. Users may remember an older company name, enter an incomplete company number, or make spelling mistakes.

FileSure Company Search addresses this problem through a search experience that supports approximate matching while providing filters and relevant company information to distinguish similar records.

## Features

### Smart Search

- Search by current company name, previous company name, or company number.
- Exact, partial, and fuzzy matching using RapidFuzz.
- Handles common spelling mistakes and incomplete search queries.
- Prioritizes exact matches and ranks results by relevance.
- Distinguishes between current-name and former-name matches.

### Advanced Filters

- Filter by state.
- Filter by company status, including Active and Inactive.
- Filter by incorporation date range.
- Filter by paid-up capital range.
- Combine multiple filters with search or use filters independently.

### User Experience

- Dynamic filter options retrieved from the backend.
- Match indicators showing whether a result matched by current name, old name, or company number.
- Company details displayed for easy identification.
- Pagination for navigating search results.
- Helpful suggestions when no results are found.
- Responsive layouts for desktop and mobile devices.
- Dedicated loading, empty, error, and invalid-input states.

## Solution and Architecture

The application follows a modular client-server architecture, separating the user interface, API layer, search logic, and data storage.

### Technology Stack

| Layer | Technology | Purpose |
| --- | --- | --- |
| Frontend | React.js | User interface and interactions |
| Build Tool | Vite | Frontend development and bundling |
| Styling | Tailwind CSS | Responsive styling |
| Backend | Python, FastAPI | REST API and business logic |
| Search | RapidFuzz | Fuzzy string matching |
| Database | SQLite | Company data storage |
| Data Processing | Pandas | CSV validation and ingestion |
| Testing | Pytest | Unit and API testing |

### Architecture

```text
                 USER
                   |
                   v
          React + Vite Frontend
                   |
          Search / Filters / UI
                   |
                   v
             FastAPI Backend
                   |
          +--------+--------+
          |                 |
          v                 v
     Search Service    Filter Metadata
          |
          v
      SQLite Database
          |
     600 Company Records
```

### Search Workflow

1. The user enters a company name, previous name, or company number.
2. The frontend sends the query and selected filters to the FastAPI backend.
3. The backend normalizes the query to make matching case-insensitive and punctuation-insensitive.
4. Exact and partial matches are identified, while RapidFuzz handles approximate spelling matches.
5. Matching records are ranked according to match type and similarity.
6. Filters are applied, and the results are returned with pagination metadata.
7. The frontend displays the matching companies along with relevant identification details.

### Matching and Ranking

The search engine uses a priority-based ranking strategy:

| Priority | Match type |
| --- | --- |
| 1 | Exact company number |
| 2 | Exact current company name |
| 3 | Exact previous company name |
| 4 | Partial current company name |
| 5 | Partial previous company name |
| 6 | Fuzzy current company name |
| 7 | Fuzzy previous company name |

Partial and fuzzy company-number matching are also supported.

This approach ensures that historical company names remain discoverable without allowing weaker matches to dominate the results.

### Database Design

SQLite stores the original seven company attributes:

- `company_number`
- `name`
- `old_name`
- `state`
- `incorporated`
- `status`
- `paid_up_capital_inr`

Additional normalized search columns and database indexes support efficient retrieval for exact and partial matches.

Fuzzy matching is performed on the filtered candidate dataset using RapidFuzz.

## Project Structure

```text
filesure/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   │       └── search.py
│   │   ├── db/
│   │   │   └── database.py
│   │   ├── services/
│   │   │   ├── company_search.py
│   │   │   └── data_loader.py
│   │   └── main.py
│   ├── data/
│   │   ├── companies.csv
│   │   └── companies.db
│   ├── tests/
│   │   └── test_search.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── services/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   └── vite.config.js
│
├── ai-chats/
├── docs/
└── .gitignore
```

## Setup Instructions

### Prerequisites

Ensure the following are installed:

- Python 3.10 or above
- Node.js 20 or above
- npm

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd filesure
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create and activate a virtual environment.

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Initialize the SQLite database from the CSV:

```bash
python -m app.db.database
```

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 3. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create a `.env` file in the frontend directory:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Start the development server:

```bash
npm run dev
```

Open the local URL provided by Vite, usually:

```text
http://localhost:5173
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | API health message |
| GET | `/health` | Health check |
| GET | `/api/companies/filters` | Retrieve available filter options |
| GET | `/api/companies/search` | Search and filter company records |

### Search API Examples

**Search by company name:**

```http
GET /api/companies/search?q=manthan
```

**Search with a spelling mistake:**

```http
GET /api/companies/search?q=mnthan
```

**Search with filters:**

```http
GET /api/companies/search?q=manthan&state=Tripura&status=Active
```

**Filter-only browsing:**

```http
GET /api/companies/search?state=Tripura&status=Inactive
```

**Search with incorporation and capital ranges:**

```http
GET /api/companies/search?q=manthan&incorporated_from=2010-01-01&incorporated_to=2025-12-31&min_paid_up_capital=100000
```

**Retrieve filter options:**

```http
GET /api/companies/filters
```

## Testing

Run the backend test suite from the `backend/` directory:

```bash
python -m pytest -v
```

The tests cover:

- Query normalization and similarity matching.
- Exact and partial company-number searches.
- Fuzzy company-name matching.
- Previous-name matching.
- State, status, date, and capital filters.
- Filter-only browsing.
- Empty-result recovery suggestions.
- API endpoint behavior.

## Deployment

The application is designed for separate frontend and backend deployment.

| Component | Suggested Platform |
| --- | --- |
| Frontend | Vercel |
| Backend | Render |
| Database | SQLite with persistent storage |

Configure `VITE_API_BASE_URL` on the frontend with the deployed backend URL.

For the backend, configure CORS to allow requests from the deployed frontend domain.

**Deployment note:** SQLite requires persistent storage in the hosting environment. Ensure the database file is retained across backend restarts and redeployments.

## Design Considerations and Future Improvements

- Introduce indexed fuzzy candidate retrieval for significantly larger datasets.
- Add database connection and query optimizations as usage grows.
- Expand automated testing with more edge cases and performance benchmarks.
- Introduce richer company profiles and additional identification information.

---

## Acknowledgements

Built as part of the FileSure Company Search assignment, with a focus on practical search quality, usability, and maintainable full-stack architecture.

**Before publishing:** Replace `<YOUR_GITHUB_REPOSITORY_URL>` with your actual repository URL, and add the live application URL once deployment is complete. Also make sure the test status in the README reflects your final passing test run.

> reduce intro, overview, features. merge all subfeature. focus on solution and archi

Agreed. The README should feel more like a technical project document than a product brochure. We'll keep the introduction short and give more space to the architecture, search methodology, implementation decisions and setup.

# FileSure | Company Search

A full-stack company discovery application built over 600 fictional company records.
Supports typo-tolerant search across current names, previous names, and company numbers.
Includes structured filters, relevance-based ranking, and a responsive search interface.

## Solution Overview

The application addresses the problem of identifying companies when users do not remember their exact registered names or company numbers.

It combines normalized text matching, fuzzy string similarity, and structured filtering to retrieve relevant company records while preserving the distinction between current and historical company names.

## Architecture

The application follows a modular client-server architecture, separating the frontend, API layer, search engine, and database.

### Technology Stack

| Component | Technology | Purpose |
| --- | --- | --- |
| Frontend | React.js, Vite | User interface and interactions |
| Styling | Tailwind CSS | Responsive UI |
| Backend | Python, FastAPI | API endpoints and business logic |
| Search Engine | RapidFuzz | Fuzzy string matching |
| Database | SQLite | Company record storage |
| Data Processing | Pandas | CSV ingestion and validation |
| Testing | Pytest | Unit and API testing |

### System Architecture

```text
                    USER
                     |
                     v
             React + Vite Frontend
                     |
          Search / Filters / Pagination
                     |
                     v
                FastAPI API
                     |
             +-------+-------+
             |               |
             v               v
        Search Service   Filter Metadata
             |
             v
       SQLite Database
             |
       600 Company Records
```

### Search Workflow

1. The user enters a company name, previous name, or company number.
2. The frontend sends the query and selected filters to the FastAPI backend.
3. The query is normalized by converting it to lowercase and removing punctuation and whitespace.
4. SQLite retrieves matching candidates through exact and partial matching, with state, status, date, and capital filters applied.
5. RapidFuzz evaluates candidate similarity to identify spelling variations and approximate matches.
6. Results are ranked by match category and similarity score.
7. The API returns paginated results along with match information and empty-result recovery suggestions.

### Matching and Ranking Strategy

The search engine supports three types of matching:

- **Exact matching:** Identifies direct matches in company names, previous names, and company numbers.
- **Partial matching:** Finds records where the search query appears within a company name or number.
- **Fuzzy matching:** Uses RapidFuzz similarity algorithms to identify likely matches despite spelling mistakes.

The ranking strategy prioritizes stronger matches:

| Priority | Match category |
| --- | --- |
| 1 | Exact company number |
| 2 | Exact current company name |
| 3 | Exact previous company name |
| 4 | Partial current company name |
| 5 | Partial previous company name |
| 6 | Fuzzy current company name |
| 7 | Fuzzy previous company name |

Partial and fuzzy company-number matches are also supported.

Current-name and previous-name matches are independently evaluated, allowing users to discover companies through historical names without confusing them with their current registered identities.

### Filtering and Result Handling

Search can be combined with the following filters:

- **State:** Filter companies by registered state.
- **Status:** Supports individual company statuses and Active/Inactive grouping.
- **Incorporation date:** Filter using a date range.
- **Paid-up capital:** Filter using minimum and maximum capital values.

Filters can also be used independently without entering a search query.

The backend exposes a separate filter metadata endpoint to dynamically retrieve available states, statuses, incorporation ranges, and capital ranges.

Results include the original company attributes, match category, match score, and matching field. Pagination allows users to navigate through all matching records.

When no results are found, the application provides alternative suggestions and information about matches available without the selected filters.

## Database Design

SQLite stores the seven original attributes from the supplied CSV:

| Column | Description |
| --- | --- |
| `company_number` | Unique company identifier |
| `name` | Current registered company name |
| `old_name` | Previous registered company name |
| `state` | Registered state |
| `incorporated` | Incorporation date |
| `status` | Current company status |
| `paid_up_capital_inr` | Paid-up capital in INR |

Additional normalized columns are maintained for search operations:

- `company_number_search`
- `name_search`
- `old_name_search`

Indexes on normalized search fields and state/status support database retrieval. Fuzzy matching is performed in Python using RapidFuzz.

## Project Structure

```text
filesure/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   │       └── search.py
│   │   ├── db/
│   │   │   └── database.py
│   │   ├── services/
│   │   │   ├── company_search.py
│   │   │   └── data_loader.py
│   │   └── main.py
│   ├── data/
│   │   ├── companies.csv
│   │   └── companies.db
│   ├── tests/
│   │   └── test_search.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── services/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   └── vite.config.js
│
├── ai-chats/
├── docs/
└── .gitignore
```

## Setup Instructions

### Prerequisites

- Python 3.10+
- Node.js 20+
- npm

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd filesure
```

### 2. Backend Setup

```powershell
cd backend

python -m venv venv
.\venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Initialize the SQLite database:

```bash
python -m app.db.database
```

Start the backend:

```bash
uvicorn app.main:app --reload
```

Backend URL: `<a href="http://127.0.0.1:8000`" target="_blank" rel="noopener">http://127.0.0.1:8000`

API documentation: `<a href="http://127.0.0.1:8000/docs`" target="_blank" rel="noopener">http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
```

Create a `.env` file inside `frontend/`:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Start the frontend:

```bash
npm run dev
```

Frontend URL: `<a href="http://localhost:5173`" target="_blank" rel="noopener">http://localhost:5173`

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | API welcome message |
| GET | `/health` | Backend health check |
| GET | `/api/companies/search` | Search and filter company records |
| GET | `/api/companies/filters` | Retrieve available filter options |

Example requests:

```http
GET /api/companies/search?q=mnthan

GET /api/companies/search?q=manthan&state=Tripura&status=Active

GET /api/companies/search?state=Tripura&status=Inactive

GET /api/companies/filters
```

## Testing

Run the backend test suite from the `backend/` directory:

```bash
python -m pytest -v
```

Tests cover query normalization, exact and fuzzy matching, previous-name searches, company-number matching, filters, pagination, filter metadata, empty-result recovery, and API behavior.

## Deployment

The application can be deployed using separate frontend and backend services.

| Component | Suggested Platform |
| --- | --- |
| Frontend | Vercel |
| Backend | Render |
| Database | SQLite with persistent storage |

Configure `VITE_API_BASE_URL` with the deployed backend URL and restrict backend CORS to the deployed frontend domain.

**Note:** SQLite requires persistent storage in the hosting environment to retain company records across restarts and redeployments.

## Future Improvements

- Indexed fuzzy candidate retrieval for larger datasets.
- Query performance benchmarking and optimization.
- Expanded automated testing and search relevance evaluation.
- Enhanced company profiles and additional company information.

This version puts the engineering decisions at the center, especially the distinction between exact, partial and fuzzy matching, and why current and previous names are handled separately.

> alright

You’re almost there. Just make sure the two backend test failures are resolved, then commit, deploy, and submit before the deadline. You’ve got this!
