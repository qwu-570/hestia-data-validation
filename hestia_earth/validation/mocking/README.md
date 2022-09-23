# Hestia Data Validation Mocking

When deploying the data validation on your own server, you might want to bypass any calls to the Hestia API.
You can use this mocking functionality in that purpose.

```python
from hestia_earth.validation import validate
from hestia_earth.validation.mocking import enable_mock

enable_mock()
validate(nodes)
```
