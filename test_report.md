# CampusRAG — Testing & Evaluation Notes

## How I Tested It
To make sure the chatbot doesn't make things up or hallucinate outside information, I tested it against 10 different prompts using our 100-row dataset (`data/college_faq.csv`). 

The setup uses `all-MiniLM-L6-v2` to generate embeddings, a FAISS `IndexFlatIP` index for cosine similarity search, and Groq (`openai/gpt-oss-20b` at `temperature=0.0`) to write the final responses. Any query scoring below a `0.35` similarity threshold gets blocked right away before the LLM even sees it.

---

## Test Results

| # | Question Asked | What Should Happen | What Actually Happened | Grounded? | Result |
| :---: | :--- | :--- | :--- | :---: | :---: |
| **1** | *"What courses are available?"* | List the main undergrad (B.Tech branches, BBA, BCA, B.Sc) and postgrad (M.Tech, MBA, MCA) programs. | Accurately listed the B.Tech specializations, BBA, BCA, B.Sc, and PG programs straight from the dataset. | Yes (Rows 1–2) | Pass |
| **2** | *"What is the admission process?"* | Explain the steps: entrance exam rank, counseling, document check, and fee payment. | Walked through the exact 4-step process from entrance rank to fee payment without adding extra fluff. | Yes (Row 14) | Pass |
| **3** | *"Does the college provide hostel facilities?"* | Confirm separate boys' and girls' hostels with Wi-Fi, security, and mess facilities. | Confirmed separate on-campus hostels for boys and girls, mentioning 24/7 security, Wi-Fi, and mess services. | Yes (Row 31) | Pass |
| **4** | *"Which programs can students study?"* | Handle different wording and still pull up the available UG and PG courses. | Semantic search matched this to the course list rows and returned all undergrad and postgrad degrees cleanly. | Yes (Rows 1–2) | Pass |
| **5** | *"What is the placement support?"* | Mention aptitude training, mock interviews, resume help, and 150+ recruiting companies. | Summarized the Training & Placement Cell's workshops, mock interviews, and 150+ annual recruiters. | Yes (Row 43) | Pass |
| **6** | *"What is the weather today?"* | Reject the question since weather isn't in the college FAQ file. | Filtered out by the `0.35` threshold and returned the exact fallback: *"I could not find this information in the provided dataset."* | Yes (Blocked) | Pass |
| **7** | *"What scholarships are available?"* | Share details on merit waivers (up to 50%), sports waivers (25%), and need-based aid (INR 30,000/yr). | Pulled all three scholarship tiers with the exact percentages and INR 30,000 amount. | Yes (Rows 27–30) | Pass |
| **8** | *"Explain the admission procedure."* | Recognize this paraphrase and explain the B.Tech admission steps. | Matched Row 14 and clearly explained the entrance exam, counseling, verification, and fee steps. | Yes (Row 14) | Pass |
| **9** | *"What is the hostel fee?"* | State the INR 75,000/year domestic fee and mention the INR 25,000 AC room option. | Gave the INR 75,000 annual hostel & mess fee and noted the optional INR 25,000 charge for AC rooms. | Yes (Rows 32–33) | Pass |
| **10** | *"What facilities does the college offer?"* | List the digital library, Wi-Fi, labs, indoor sports complex, cafeteria, and medical center. | Listed all six campus facilities accurately from the dataset without inventing anything extra. | Yes (Row 51) | Pass |

---

## Takeaway
All 10 test cases passed. The semantic search handled rephrased questions well (like asking *"Which programs can students study?"* instead of *"What courses are available?"*), and the `0.35` cutoff reliably stopped unrelated questions from triggering hallucinations.
