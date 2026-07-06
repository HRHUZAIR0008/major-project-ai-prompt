PROMPT_TEMPLATES = {
    "qa": {
        "short": """Answer the following question accurately and concisely.
Question: {user_input}
Give only the essential answer in simple language.""",

        "detailed": """Act as a knowledgeable teacher. Answer the following question accurately.
Question: {user_input}
Explain the concept in detail, include examples where useful, and organize the answer clearly.""",

        "beginner": """Act as a friendly tutor for a first-year engineering student.
Question: {user_input}
Explain in simple English, avoid unnecessary jargon, use a real-life example, and finish with a short key takeaway."""
    },

    "summary": {
        "short": """Summarize the following text in 3 to 5 concise sentences:
{user_input}""",

        "detailed": """Read the following text carefully and create a structured summary.
Include the main idea, important supporting points, and conclusion.
Text:
{user_input}""",

        "beginner": """Summarize the following text for a beginner using simple English.
Use short sentences and bullet points where helpful. Do not add facts that are not in the text.
Text:
{user_input}"""
    },

    "creative": {
        "short": """Create a short and engaging piece of creative content based on:
{user_input}
Keep it concise and original.""",

        "detailed": """Act as a creative writer. Create original content based on:
{user_input}
Use vivid descriptions, a clear structure, and an engaging style. Add suitable details while staying relevant to the topic.""",

        "beginner": """Create simple, easy-to-understand creative content based on:
{user_input}
Use clear language, an interesting flow, and a positive, engaging tone."""
    },

    "study": {
        "short": """Give practical study tips for this request:
{user_input}
Provide a short actionable list.""",

        "detailed": """Act as an academic study coach. Create a practical and realistic plan for:
{user_input}
Include priorities, step-by-step actions, time management advice, revision strategy, and common mistakes to avoid.""",

        "beginner": """Help a student with this study-related request:
{user_input}
Use simple English and give clear steps that can be followed immediately. Keep the advice realistic and encouraging."""
    }
}

def build_prompt(function_name, user_input, prompt_style):
    function_prompts = PROMPT_TEMPLATES.get(function_name)
    if not function_prompts:
        raise ValueError("Invalid function selected.")

    template = function_prompts.get(prompt_style, function_prompts["beginner"])
    return template.format(user_input=user_input)
