import ollama


client = ollama.Client(host= 'http://127.0.0.1:11434')

def get_ollama_response(message):
    result = client.chat(
        model='qwen2.5:7b',
        messages=message[-10:],
        stream=False
    )
    return result.message.content

if __name__ == '__main__':
    get_ollama_response('你是谁')
