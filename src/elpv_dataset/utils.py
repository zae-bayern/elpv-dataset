# SPDX-FileCopyrightText: 2018, 2024 Sergiu Deitsch <sergiu.deitsch@gmail.com>
#
# SPDX-License-Identifier: Apache-2.0

import os

import numpy as np
from PIL import Image


def load_dataset(
    fname: str | os.PathLike[str] | None = None, *, return_module_ids: bool = False
) -> tuple[np.ndarray, ...]:
    """Load the solar cell images and their annotations.

    Parameters
    ----------
    fname : str or os.PathLike, optional
        Labels file. Image paths in the file are relative to its directory. By
        default, the labels of the packaged dataset are used.
    return_module_ids : bool, optional
        Whether to also return the ID of the solar module of each cell.

    Returns
    -------
    images : numpy.ndarray
        Solar cell images.
    probs : numpy.ndarray
        Defect probability of each cell.
    types : numpy.ndarray
        Type of the solar module of each cell, either ``mono`` or ``poly``.
    module_ids : numpy.ndarray
        ID of the solar module each cell was extracted from. Only returned if
        `return_module_ids` is set.
    """
    if fname is None:
        fname = os.path.join(os.path.dirname(__file__), 'data', 'labels.csv')

    columns = [('path', '|S19'), ('probability', '<f8'), ('type', '|S4')]

    if return_module_ids:
        columns.append(('module_id', '<i8'))

    data = np.genfromtxt(fname, dtype=columns)
    image_fnames = np.char.decode(data['path'])
    probs = data['probability']
    types = np.char.decode(data['type'])

    def load_cell_image(fname):
        with Image.open(fname) as image:
            return np.asarray(image)

    dir = os.path.dirname(fname)

    images = np.array([load_cell_image(os.path.join(dir, fn)) for fn in image_fnames])

    if return_module_ids:
        return images, probs, types, data['module_id']

    return images, probs, types
