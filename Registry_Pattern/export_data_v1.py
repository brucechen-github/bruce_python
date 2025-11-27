import json
from typing import Any

type Data = dict[str, Any]

# Expected type 'Data', got 'dict[str, str | int]' instead

# class Data:
#     pass

def export_pdf(data:Data):
    print('export pdf')

def export_json(data: Data) -> None:
    print(json.dumps(data, indent=2))

def export_data(data: Data, format: str):
    if format == 'pdf':
        export_pdf(data)
    elif format == 'json':
        export_json(data)
    else:
        raise ValueError('No exporter for the format')


if __name__ == '__main__':
    sample_data: Data = {'name':'bruce', 'age':20}
    export_data(sample_data, 'json')
    export_data(sample_data, 'pdf')