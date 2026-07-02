## 1. What do you treat as a memory versus ignore, and how did you decide?

I only store information that is useful in future conversations. This includes things like the user's name, profession, company, hobbies, diet, goals, hometown, and preferences. I ignore greetings, weather, temporary emotions, jokes because they are not useful in later conversations. This keeps the memory small and focused on long-term facts.

## 2. How does extraction work — when does it run, and what does it cost per message?

For every user message, the chatbot sends the current message along with the user's stored memories to the Groq LLM. The LLM generates a reply and also returns any new long-term memories in JSON format. If there is nothing worth remembering, it returns an empty memory object. This means one LLM API call is made for each user message.

## 3. Walk us through exactly what happens in storage at step 5 (the job change).

When the user says, "I left Stripe.I'm a PM at Notion now."the LLM extracts the updated company and profession. The chatbot checks whether those memory keys already exist in the SQLite database. Since they do, the existing values are updated with the new ones instead of creating duplicate records. As a result, future conversations use the latest information.

## 4. How do you retrieve relevant memories for a given message, and why that approach at this scale?

Whenever a user sends a message, the chatbot first loads all memories associated with that user from the SQLite database. These memories are included in the prompt sent to the LLM, allowing it to answer using previous knowledge. Since this project stores only a small number of key-value memories per user, retrieving all memories is simple, fast, and sufficient for this scale.

## 5. If this ran for 100k users over a year, what breaks first and what would you change?

The biggest limitation would be sending every memory to the LLM on every request. As the amount of stored information grows, prompts become larger, response time increases, and API costs become higher. To improve this, I would retrieve only memories relevant to the current conversation using semantic search or embeddings. I would also move from SQLite to a production database such as PostgreSQL and add caching to improve performance.