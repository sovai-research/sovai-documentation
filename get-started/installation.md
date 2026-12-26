# 💻 Installation

## Install

### Data package

To read data into pandas or polars:

```sh
pip install sovai
```

### Full package

With the plots, reports and analysis methods:

```sh
pip install "sovai[full]"
```

## Sign in and read

```python
import sovai as sov

sov.token_auth(token="add_your_token_here")
sov.data("bankruptcy")
```

You do this once per computer. `sov.token_auth()` checks the token and saves it in your own settings folder: `~/.config/sovai/credentials`, on Windows `%APPDATA%\sovai\credentials`. On a server, set the environment variable `SOVAI_API_KEY` instead.

{% hint style="info" %}
**New in 0.3.1.** Up to version 0.3.0 the token went into a file `.env` in the working folder. Keep such a file out of git. It is still read, and before the settings folder.
{% endhint %}

{% hint style="success" %}
**The best way to familiarize yourself with this powerful library is to head straight to the**[ **tutorial section.**](tutorials.md)
{% endhint %}

## Environment

* **Python 3.10 to 3.13.** The data package also runs on 3.14. The full package needs a C compiler there, so use 3.11 to 3.13 for it.
* **A 64-bit version of Linux, macOS or Windows.** No compiler is needed on Python 3.10, 3.11 and 3.13.
* **pandas 2 or 3.**

To avoid conflicts with other packages, use a virtual environment, e.g. [python3 virtualenv](https://docs.python.org/3/tutorial/venv.html).

```sh
# Create a virtual environment
python -m venv yourenvname

# Activate the virtual environment
source yourenvname/bin/activate  # For Unix/Linux
yourenvname\Scripts\activate  # For Windows

# Install sovai, and ipykernel for notebooks
pip install sovai ipykernel

# Create notebook kernel
python -m ipykernel install --user --name yourenvname --display-name "display-name"
```

## Dependencies

`pip` installs everything that is needed. The data package brings about 15 other packages. The full package brings about 160 and takes about 1.4 GB. The lists are on [PyPI](https://pypi.org/project/sovai/).

{% hint style="info" %}
This page describes version 0.3.1. Up to version 0.2.88, `pip install sovai` brought 135 packages. If your code uses one of them, such as `skfolio` or `s3fs`, install it yourself or take `sovai[full]`.
{% endhint %}
