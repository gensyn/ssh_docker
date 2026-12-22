class _Marker:
    def __init__(self, key, *args, **kwargs):
        self._key = key
        self.description = kwargs.get("description")
        self.default = kwargs.get("default")

    def __hash__(self):
        return hash(self._key)

    def __eq__(self, other):
        return self._key == (other._key if isinstance(other, _Marker) else other)


class Required(_Marker):
    """Mark a schema key as required."""


class Optional(_Marker):
    """Mark a schema key as optional."""


class Schema:
    """Mock voluptuous Schema."""

    def __init__(self, schema=None):
        """Initialize the schema."""
        self.schema = schema

    def __call__(self, data):
        """Apply schema defaults."""
        result = dict(data)
        for marker in self.schema:
            if isinstance(marker, _Marker) and marker.default is not None:
                result.setdefault(marker._key, marker.default)
        return result


def All(*args):
    """Mock All validator - returns last argument."""
    return args[-1] if args else {}


def Range(min=None, max=None):  # pylint: disable=redefined-builtin
    """Mock Range validator - pass through."""
    return int
