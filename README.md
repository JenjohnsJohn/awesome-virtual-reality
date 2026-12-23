# awesome-virtual-reality

**Developer preview · MIT**

## Purpose

Plan snap turns that reach a target heading with bounded increments. This original, compact exercise turns the curated reading path into a reproducible invariant.

## Official reading path

- [WebXR Device API](https://www.w3.org/TR/webxr/)
- [Immersive Web accessibility considerations](https://www.w3.org/TR/xaur/)

## Reproduce

Prerequisite: Python 3.12 or later.

```sh
python -m unittest -v
```

The tests use synthetic inputs, require no credentials and make no network calls.

## Example

Run the test command, change one synthetic input in `test_app.py`, and rerun it to observe the documented invariant and rejection behavior.

## Limitations

The exercise is an offline comfort-oriented math model. It does not access a headset, track a user, render stereoscopic content or make medical comfort claims.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

