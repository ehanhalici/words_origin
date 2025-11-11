import json


class ColoredFormatter(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, list):
            return self.format_list(obj)
        if isinstance(obj, dict):
            return self.format_dict(obj)

        return json.JSONEncoder.encode(self,obj)
    def format_dict(self, d):
        return "{" + ", ".join(f"\033[91m{repr(k)}\033[0m: \033[94m{repr(v)}\033[0m" for k, v in d.items()) + "}"

    def format_list(self, l):
        return "[" + ", ".join(map(self.encode, l)) + "]"



def json_dumps(obj):
    return json.dumps(obj=obj, cls=ColoredFormatter, indent=4)