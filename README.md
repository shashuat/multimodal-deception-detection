# multimodal-deception-detection


### Setup python environment
- Download requirements
```bash
pip install -r requirements.txt
```

- Create `config.py` if needed to indicate where to find data (`DATA_PATH`)

- Run `setup.py` to check the setup

### Note: use setup env
```py
from setup import get_env

ENV = get_env()
>>> ENV
{
    'DATA_PATH': '/path/to/data',
    ...
}
```