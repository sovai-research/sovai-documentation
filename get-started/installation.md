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

sov.token_auth(token="add_your_subscriber_token_here")
sov.data("bankruptcy")
```

`sov.token_auth()` saves the token in a file named `.env` in the working folder. Keep that file out of git. On a server, set the environment variable `SOVAI_API_KEY` instead.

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

`pip` installs everything that is needed. The data package brings 15 other packages (17 on Python 3.10). The full package brings about 160 and takes about 1.4 GB. The lists are on [PyPI](https://pypi.org/project/sovai/).

{% hint style="info" %}
This page describes version 0.3.0. Up to version 0.2.88, `pip install sovai` brought 135 packages. If your code uses one of them, such as `skfolio` or `s3fs`, install it yourself or take `sovai[full]`.
{% endhint %}
