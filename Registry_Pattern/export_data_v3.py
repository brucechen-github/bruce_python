import json
from functools import wraps
from typing import Any, Callable

from Registry_Pattern.export_data_v1 import export_pdf

type Data = dict[str, Any]

# Expected type 'Data', got 'dict[str, str | int]' instead

# class Data:
#     pass

type ExportFn = Callable[[Data], None]

exporters: dict[str, ExportFn] = {

}

def register_exporter(format: str)->Callable[[ExportFn],ExportFn]:
    def decorator(fn: ExportFn) -> ExportFn:
        @wraps(fn)
        def wrapper(data: Data):
            return fn(data)
        exporters[format] = wrapper
        return wrapper
    return decorator

@register_exporter('pdf')
def export_pdf(data:Data):
    print('export pdf')


@register_exporter('json')
def export_json(data: Data) -> None:
    print(json.dumps(data, indent=2))



def export_data(data: Data, format: str):
    exporter = exporters.get(format)
    if exporter is None:
        raise ValueError()
    exporter(data)
    # if format == 'pdf':
    #     export_pdf(data)
    # elif format == 'json':
    #     export_json(data)
    # else:
    #     raise ValueError('No exporter for the format')


if __name__ == '__main__':
    sample_data: Data = {'name':'bruce', 'age':20}
    export_data(sample_data, 'json')
    export_data(sample_data, 'pdf')