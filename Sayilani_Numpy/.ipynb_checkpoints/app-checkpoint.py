{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 36,
   "id": "afa6180a-04a0-4d10-985d-6ac3449f0e05",
   "metadata": {},
   "outputs": [],
   "source": [
    "from flask import Flask"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 38,
   "id": "37fd5e38-1759-4a41-b3de-c787f30e1ddf",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      " * Serving Flask app '__main__'\n",
      " * Debug mode: on\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.\n",
      " * Running on http://127.0.0.1:5000\n",
      "Press CTRL+C to quit\n",
      "Exception in thread Thread-57 (run):\n",
      "Traceback (most recent call last):\n",
      "  File \"D:\\Anaconda\\Lib\\threading.py\", line 1075, in _bootstrap_inner\n",
      "    self.run()\n",
      "  File \"D:\\Anaconda\\Lib\\threading.py\", line 1012, in run\n",
      "    self._target(*self._args, **self._kwargs)\n",
      "  File \"C:\\Users\\ADMIN\\AppData\\Local\\Temp\\ipykernel_11616\\2566001028.py\", line 10, in run\n",
      "  File \"D:\\Anaconda\\Lib\\site-packages\\flask\\app.py\", line 625, in run\n",
      "    run_simple(t.cast(str, host), port, self, **options)\n",
      "  File \"D:\\Anaconda\\Lib\\site-packages\\werkzeug\\serving.py\", line 1106, in run_simple\n",
      "    run_with_reloader(\n",
      "  File \"D:\\Anaconda\\Lib\\site-packages\\werkzeug\\_reloader.py\", line 441, in run_with_reloader\n",
      "    signal.signal(signal.SIGTERM, lambda *args: sys.exit(0))\n",
      "  File \"D:\\Anaconda\\Lib\\signal.py\", line 58, in signal\n",
      "    handler = _signal.signal(_enum_to_int(signalnum), _enum_to_int(handler))\n",
      "              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n",
      "ValueError: signal only works in main thread of the main interpreter\n"
     ]
    }
   ],
   "source": [
    "from threading import Thread\n",
    "\n",
    "app = Flask(__name__)\n",
    "\n",
    "@app.route(\"/\")\n",
    "def home():\n",
    "    return \"Hello from Karachi!\"\n",
    "\n",
    "def run():\n",
    "    app.run(debug=True,port=5000)\n",
    "\n",
    "t = Thread(target=run)\n",
    "t.start()\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "7ed56556-8215-4487-a3c1-35ee38d83782",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
