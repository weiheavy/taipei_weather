import requests
import re
import demjson3
import json

def remove_key_E(obj):
    if isinstance(obj, dict):
    
        result = {}
        
        for k, v in obj.items():
            
            if k != "E":
                
                result[k] = remove_key_E(v)
                             
        
    elif isinstance(obj, list):
        return [remove_key_E(i) for i in obj]
    else:
        return obj

jsfile = 'https://www.cwa.gov.tw/Data/js/Observe/County/65.js'
res = requests.get(jsfile)
text = res.text

match = re.search(r'var\s+\w+\s*=\s*({.*});', text, re.DOTALL)

if match:
    js_object_text = match.group(1)

    data = demjson3.decode(js_object_text)

    
    data = remove_key_E(data)

    
    with open('taipei_weather.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("✅ 成功解析並儲存 taipei_weather.json")

    
    print(json.dumps(data, ensure_ascii=False, indent=2))

else:
    print("❌ 找不到資料")