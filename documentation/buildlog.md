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


