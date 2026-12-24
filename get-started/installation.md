# 💻 Installation

## Install

<pre class="language-python"><code class="lang-python"><strong>import sovai as sov
</strong><strong>sov.token_auth(token="add_your_token_here")
</strong></code></pre>

### Full package

<pre><code><strong>pip install "sovai[full]"
</strong></code></pre>

{% hint style="success" %}
**The best way to familiarize yourself with this powerful library is to head straight to the**[ **tutorial section.**](tutorials.md)
{% endhint %}

### Data package

If you only want to download data into pandas please use the much lighter package.&#x20;

```
pip install sovai
```

```python
import sovai as sov
sov.data("bankruptcy")
```

## Environment

* Python 3.10 or later (`pip install "sovai[full]"` needs Python 3.11 or later for the time-series feature extraction and SEC filing tools)
* A 64-bit version of Linux, macOS or Windows

In order to avoid potential conflicts with other packages, it is strongly recommended to use a virtual environment, e.g. [python3 virtualenv](https://docs.python.org/3/tutorial/venv.html).

```sh
# Create a virtual environment
python -m venv yourenvname

# Activate the virtual environment
source yourenvname/bin/activate  # For Unix/Linux
yourenvname\Scripts\activate  # For Windows

# Install sovai
pip install sovai

# Create notebook kernel
python -m ipykernel install --user --name yourenvname --display-name "display-name"
```

## Dependencies

`pip` installs everything that is needed. The full list is on [PyPI](https://pypi.org/project/sovai/).

From version 0.3.0, which is not released yet, `pip install sovai` brings only what is needed to read data, 15 packages instead of 135. Plots, reports and the analysis methods need `sovai[full]`.
