# https://github.com/pydantic/pydantic/issues/1223
# https://github.com/pydantic/pydantic/pull/3179
# Migrated to pydantic v2
import inspect
from pydantic import BaseModel, create_model
from typing import Union


def optional(*fields):
    def dec(_cls):
        if not fields:
            # Make all fields optional
            new_fields = {}
            for name, field_info in _cls.model_fields.items():
                # Make annotation optional (e.g., str -> str | None)
                new_annotation = Union[field_info.annotation, type(None)]
                # Keep default or set to None if no default
                new_default = field_info.default if field_info.default is not ... else None
                new_fields[name] = (new_annotation, new_default)
            # Create a new model with optional fields
            _cls = create_model(_cls.__name__, __base__=_cls.__bases__, **new_fields)
        else:
            # Make specific fields optional (create new model for each)
            new_fields = {}
            for name, field_info in _cls.model_fields.items():
                if name in fields:
                    new_annotation = Union[field_info.annotation, type(None)]
                    new_default = field_info.default if field_info.default is not ... else None
                else:
                    new_annotation = field_info.annotation
                    new_default = field_info.default
                new_fields[name] = (new_annotation, new_default)
            _cls = create_model(_cls.__name__, __base__=_cls.__bases__, **new_fields)
        return _cls

    if fields and inspect.isclass(fields[0]) and issubclass(fields[0], BaseModel):
        cls = fields[0]
        fields = tuple(cls.model_fields.keys())  # Use model_fields instead of __fields__
        return dec(cls)
    return dec
