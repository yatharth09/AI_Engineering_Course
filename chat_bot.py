import dotenv 
import os
from openai import OpenAI

dotenv.load_dotenv()








class chatBot:
    def __init__(self):
        self.llm = OpenAI(
                api_key=os.getenv('GROQ_API_KEY'),
                base_url='https://api.groq.com/openai/v1'
            )
        self.messages = [{
                            "role": "system",
                            "content": "You are a helpful assistant. Your name is Neon_bot. Introduce yourself in the first message, give short and helpful answers "
                        }]
        self.total_tokens = 0

    def trim_messages(self, max_number=4):
        if len(self.messages) < max_number:
            return
        system_messages = [m for m in self.messages if m["role"] == "system"]
        other_messages = [m for m in self.messages if m["role"] != "system"]

        trimmed_messages = other_messages[-max_number:]

        self.messages = [*system_messages, *trimmed_messages]

    def bot(self, message):
        
        self.messages.append({"role": "user", "content": message})
        response = self.llm.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=self.messages,
            stream=True)

        response_text = ""
        for chunk in response:
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    print(delta, end='', flush=True)
                    response_text += delta

            if chunk.usage:
                self.total_tokens += chunk.usage.total_tokens

        print()  # Print a newline after the response is complete
        
       
        self.messages.append({"role": "assistant", "content": response_text})

        self.trim_messages()

        return response_text


    def chat(self):
        while True:
            user_input = input("Ask me anything: (Type 'q' to terminate): ").strip().lower()
            if user_input == 'q':
                print("Terminating the chat bot. Goodbye!")
                break
            
            self.bot(user_input)

    def report(self):
        for message in self.messages:
            print(message)
        print(f'Total tokens used in this session: {self.total_tokens}')

def main():
    bot = chatBot()
    bot.chat()
    bot.report()


if __name__ == "__main__":
    main()