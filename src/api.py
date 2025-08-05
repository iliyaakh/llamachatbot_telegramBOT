import json as j 
import requests as re

def call_llama(model ,prompt ,stream = False):
    url = 'http://localhost:11434/api/generate'
    data = {'model' : model ,
            'prompt' : prompt ,
            'stream' : stream }
    
    json_data = j.dumps(data)
    response = re.post(url, data = json_data, headers = {'Content_Type' : 'application/json'} )
    if response.status_code == 200:
        return response.json()
    else:
        return f'Error in respone --> {response.status_code}'
    
if __name__ == '__main__':
    model = 'llama3.2'
    prompt = input('please enter your question')
    print(call_llama(model, prompt, stream=False)['response'])
    