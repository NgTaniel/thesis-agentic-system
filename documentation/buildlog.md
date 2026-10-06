## Thesis buildlog
Current scope of the project and problem is


### Semester Break
- Agreed on the current direction to be the above following
- Design decisions and rationale here...

### Week 1 Term 3 2026
### September 18th
- Initialised the frontend and backend of the application, after a clear discussion, to ensure all packages and software are up-to-date for project development

- Testing the interrupt logic in `graph.py`, the purpose of this is to ensure proper running and understanding the purpose of interrupts (i.e. execution pause) for the upcoming workflow (more context to be added)

### September 19th
- Renamed test file for experimentation and relevance
- Setting up the Claude key for LLM powering (https://docs.langchain.com/oss/python/integrations/providers/anthropic)
- Deciding between Opus vs Sonnet, where is Opus is used for in-depth complex tasks and required a subscription on my end. Sonnet is free for the developer and client side, accommodates faster execution and token cost savings for more straightforward tasks, tool interactions, or code gen
- Decided to proceed with Sonnet for more efficient token usage at this time
- Tested the claude call works using the langchain anthropic import, will fix the Claude LLM console key and other potential config-related issues

### September 20th
- Encountered an API key error due to incorrect scope (switched from organisation to default)...
- Now after fixing the API key auth issue, "langchain_anthropic.chat_models.AnthropicInvalidRequestError: Error code: 400 - {'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits.'}, 'request_id': 'req_011CfEmDvu6To6nSXMCH4zpu'}". May require to Add Funds: Log into the Anthropic Console, go to Plans & Billing, and add credits to your account
- The difference between Default and Organisation ...

### September 21st
- iRECs drafting

### September 22nd
- Came up with survery questions and setup a revised architecture diagram

### September 24th
- Setup the initial frontend based on figma prototype design ...
- Set the source of the backend to execute the backend and logic server-side ...
- Focus on the guest side before authenticated users to save progress

### September 25th
- Meeting with supervisor and discussed the following:

- Based on the billing issue from September 20th, suggested to move to open source ...

### September 28th
-  Setup with the open source Agent key ...
- LangChain (via LangGraph) provides the workflow framework ... 
- An agentic system goes beyond simple question-and-answer prompts. It allows an AI to act autonomously over multiple steps—using tools, making decisions, maintaining memory, and correcting errors until a goal is me ... (to be re-summarised)

### September 29th
- Shared my drive ...
- Restructured the buttons for the chatbox ...

### September 30th - October 1st
- Began structuring my final report for
- Testing the agent implementation ...
- Set the gate prompt ...
- Justified the agent's temperature setting ...

### October 2nd
- Aligned field descriptions and prompts with the project's context, changes from documentation ...
- Further progress with final report findings

### October 3rd
- Testing the final_gate, which is the ...
- Reviewed test and credit usage from Openrouter was successful ...
- Initial success with the gate and follow-up responses, particularly with the failed cases ... 
- Setting up the attempt cap ...
- Verified both success and fail cases are running as expected ...

### October 6th
- Renamed frontend to client and backend to server to shift interpretation from which code lives in which stack to who initiates requests and interacts with the data
- Removed caching to reduce server workload and minimise corruption ...
- Test_prompts.txt ...
- Added a prompt to allow the agent to be more specific with the hints the more attempts the student users do ...
- Discussed with supervisor about setting up the experimentation for upcoming data collection, featuring the need to have an MVP ready for the participants. 