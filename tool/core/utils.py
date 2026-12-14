import inspect
from  typing import Any, Callable
from pydantic import Field, create_model

def create_params_model(func: Callable, param_description={}):
    model_name = f"{func.__name__}_params"
    args = {}
    sig = inspect.signature(func)
    for pname, param in sig.parameters.items():
        py_type = param.annotation if param.annotation is not param.empty else Any
        desc = param_description.get(pname, "")
        if param.default is param.empty:
            args[pname] = (py_type, Field(..., description=desc))
        else:
            args[pname] = (py_type, Field(default=param.default, description=desc))
    return create_model(model_name, **args)

