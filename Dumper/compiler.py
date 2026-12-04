TYPES_BLACKLIST = ['Comparison']
STANDART_TYPES = {
    'Filter': {
        1: {
            'name': 'string'
        }, 
        2: {
            'intValue': 'int'
        },
        3: {
            'floatValue': 'float'
        },
        4: {
            'stringValue': 'string'
        },
        5: {
            'comparison': 'Comparison'
        },
        6: {
            'stringsValue': 'RepeatedField string'
        }
    },
}

STANDART_ENUMS = {
    'Comparison': {
        'Equals': 0,
        'NotEquals': 1, 
        'GreaterThan': 2,
        'GreaterThanOrEqual': 3,
        'LessThan': 4,
        'LessThanOrEqual': 5,
        'In': 6,
        'NotIn': 7
    }
}


def to_snake_case_upper(s):
    result = []
    for i, char in enumerate(s):
        if char.isupper() and i > 0:
            result.append('_')
        result.append(char.upper())
    return ''.join(result)

f = open("dump.astandy", "r")

classes = eval(next(f))
listeners = eval(next(f))
types = eval(next(f))
types.update(STANDART_TYPES)
enums = eval(next(f))
enums.update(STANDART_ENUMS)

print(types)

py_services = '''#This file was automatically generated!

from Astandy.errors import AstandyRPCException
from Astandy.schemes.messages_pb2 import Response
from .schemes_pb2 import *

'''

for cls in classes:
    if not classes[cls]: continue

    py_services += f"class {cls.decode()}:"

    for method in classes[cls]:
        py_services += f'''    
    @staticmethod
    def {method['method'].decode()}Request(request: {method['request'].decode()}{', cipher' if method['encrypt'] else ''}): 
        msg = request.SerializeToString()
        {'msg = cipher.encrypt(msg)' if method['encrypt'] else ''}
        return {method['code']}, msg # Xmm: {method['xmm']}

    @staticmethod
    def {method['method'].decode()}Response(response: Response{', cipher' if method['encrypt'] else ''}) -> {method['response'].decode()}:
        if response.exception.code:
            raise AstandyRPCException(response.exception)

        data = response.data[0].one 
        {'data = cipher.decrypt(data)' if method['encrypt'] else ''}
        msg = {method['response'].decode()}()
        msg.ParseFromString(data)

        return msg
'''
    
    py_services += "\n"

proto = '''//This file was automatically generated!
syntax = "proto3";

package Astandy.generated;

'''

for enum_name, fields in enums.items():
    proto += f"enum {enum_name} {'{'}"
    for enum_value, enum_num in fields.items():
        proto += f" {enum_name}_{enum_value} = {enum_num};"
    proto += '''}
'''

def fix_type(field_type):
    if field_type in ["int"]:
        return "int32"
    elif field_type in ["long", "ulong"]:
        return "int64"
    elif field_type == "ByteString":
        return "bytes"
    return field_type

for message_name, fields in types.items():
    if message_name in TYPES_BLACKLIST: continue

    proto += f"message {message_name} {'{'}"
    
    for field_number in sorted(fields, key=lambda x: int(x)):
        field_info = fields[field_number]
        
        for field_name, field_type in field_info.items():
            if field_type.startswith("RepeatedField"):
                _, repeated_type = field_type.split(" ", 1)
                proto += f"  repeated {fix_type(repeated_type)} {field_name} = {field_number};"
            elif field_type.startswith("MapField"):
                _, key_type, value_type = field_type.split(" ", 2)
                proto += f"  map<{fix_type(key_type)}, {fix_type(value_type)}> {field_name} = {field_number};"
            else:
                proto += f"  {fix_type(field_type)} {field_name} = {field_number};"
    proto += '''}
'''

py_listeners = '''#This file was automatically generated!

from collections.abc import Callable
from functools import lru_cache

from google.protobuf.message import Message

import Astandy
from Astandy.listener import Listener
from Astandy.types.update import Update
from Astandy.enums.events import Event
from .schemes_pb2 import *


class GeneratedUpdate(Update):
    def __init__(self):
        super().__init__()
        self.data: Message = None 

    def __str__(self):
        return f'{self.__class__.__name__}(event={self.event.name},data={self.data})'

class GeneratedEvent(Event):
'''

for listener in listeners:
    for event in listeners[listener]:
        py_listeners += f"    {to_snake_case_upper(listener.decode())}_{to_snake_case_upper(event['name'].decode())} = {event['code']}\n"

py_listeners += '''
    @staticmethod
    @lru_cache(None)
    def has_value(item):
        return item in [v.value for v in GeneratedEvent.__members__.values()]

'''

for listener in listeners:
    for event in listeners[listener]:
        py_listeners += f'''
class {listener.decode()}{event['name'].decode()[0].upper()}{event['name'].decode()[1:]}Update(GeneratedUpdate):
    event = GeneratedEvent.{to_snake_case_upper(listener.decode())}_{to_snake_case_upper(event['name'].decode())}
    def __init__(self, payload: bytes):
        super().__init__()
        self.data = {event['event'].decode()}()
        self.data.ParseFromString(payload)
class {listener.decode()}{event['name'].decode()[0].upper()}{event['name'].decode()[1:]}Listener(Listener):
    event = GeneratedEvent.{to_snake_case_upper(listener.decode())}_{to_snake_case_upper(event['name'].decode())}
    def __init__(self, callback):
        super().__init__(callback)
    async def call(self, client, update: {listener.decode()}{event['name'].decode()[0].upper()}{event['name'].decode()[1:]}Update):
        await self._callback(client, update)
class {listener.decode()}{event['name'].decode()[0].upper()}{event['name'].decode()[1:]}:
    def {listener.decode()}{event['name'].decode()[0].upper()}{event['name'].decode()[1:]}(self) -> Callable:
        def decorator(func: Callable) -> Callable:
            self._dp.add_listener({listener.decode()}{event['name'].decode()[0].upper()}{event['name'].decode()[1:]}Listener(func))
            return func
        return decorator
'''

py_listeners += '''
class GeneratedEvents('''

for listener in listeners:
    for event in listeners[listener]:
        py_listeners += f"{listener.decode()}{event['name'].decode()[0].upper()}{event['name'].decode()[1:]},"

py_listeners += f'''): pass

GENERATED_UPDATES = {"{"}'''
GENERATED_UPDATES = {}


for listener in listeners:
    for event in listeners[listener]:
        if event['code'] not in GENERATED_UPDATES:
            GENERATED_UPDATES[event['code']] = []

        GENERATED_UPDATES[event['code']].append(f"{listener.decode()}{event['name'].decode()[0].upper()}{event['name'].decode()[1:]}Update")

for code in GENERATED_UPDATES:
    py_listeners += f"{code}: [{','.join(GENERATED_UPDATES[code])}],"


py_listeners += '''}
UPDATE_INDEX = {'''

for code in GENERATED_UPDATES:
    py_listeners += f"{code}: 0, "

py_listeners += '}'


docs = '''# Raw

## Raw services

'''

for cls in classes:
    if not classes[cls]: continue

    docs += f'### {cls.decode()}\n'
    for method in classes[cls]:
        docs += f'''    
#### {method['method'].decode()}

```python
request = {method['request'].decode()}()
# some vars here

response = client.raw.{cls.decode()}.{method['method'].decode()}Response(
    await client.send_request(
        *client.raw.{cls.decode()}.{method['method'].decode()}Request(
            request{',client.cipher' if method['encrypt'] else ''}
        )
    ){',client.cipher' if method['encrypt'] else ''}
)

client.logger.info(f'{method['method'].decode()} response: {'{response}'}')
```
'''
        
docs += '''
----------------

## Raw listeners

'''


for listener in listeners:
    if not listeners[listener]: continue
    docs += f'### {listener.decode()}\n'
    for event in listeners[listener]:
        docs += f'''
#### {event['name'].decode()}
 
```python
@client.{listener.decode()}{event['name'].decode()[0].upper()}{event['name'].decode()[1:]}()
async def {to_snake_case_upper(listener.decode()).lower()}(client, event: {listener.decode()}{event['name'].decode()[0].upper()}{event['name'].decode()[1:]}Update):
    client.logger.info(f'response: {'{event}'}')
```
'''
        continue
        

open("services.py", "w+").write(py_services)
open("schemes.proto", "w+").write(proto)
open("listeners.py", "w+").write(py_listeners)
open("raw.md", "w+").write(docs)