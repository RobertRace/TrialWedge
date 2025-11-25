# TrialWedge

A Python program for printing Trial Wedge patterns.

## Features

- Print regular wedge (triangle) patterns
- Print inverted wedge patterns
- Create diamond patterns by combining wedges
- Customizable height for all patterns

## Usage

Run the application directly:

```bash
python trial_wedge.py
```

Or import and use in your own code:

```python
from trial_wedge import print_wedge, print_inverted_wedge

# Print a wedge with height 5
print(print_wedge(5))

# Print an inverted wedge with height 3
print(print_inverted_wedge(3))
```

## Example Output

```
=== Trial Wedge Example ===

Regular Wedge (height=5):
    *
   ***
  *****
 *******
*********

Inverted Wedge (height=5):
*********
 *******
  *****
   ***
    *
```

## Running Tests

```bash
python -m pytest test_trial_wedge.py -v
```

## License

Apache License 2.0
