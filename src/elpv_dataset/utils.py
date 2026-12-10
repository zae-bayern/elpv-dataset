# SPDX-FileCopyrightText: 2018, 2024 Sergiu Deitsch <sergiu.deitsch@gmail.com>
#
# SPDX-License-Identifier: Apache-2.0

import os

import numpy as np
from PIL import Image


def load_dataset(fname=None):
    if fname is None:
        fname = os.path.join(os.path.dirname(__file__), 'data', 'labels.csv')

    data = np.genfromtxt(
        fname, dtype=['|S19', '<f8', '|S4'], names=['path', 'probability', 'type']
    )
    image_fnames = np.char.decode(data['path'])
    probs = data['probability']
    types = np.char.decode(data['type'])

    def load_cell_image(fname):
        with Image.open(fname) as image:
            return np.asarray(image)

    dir = os.path.dirname(fname)

    images = np.array([load_cell_image(os.path.join(dir, fn)) for fn in image_fnames])

    return images, probs, types
