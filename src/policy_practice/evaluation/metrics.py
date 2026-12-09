"""Per-label + macro F1, accuracy/confusion matrix, precision, inter-annotator agreement (Cohen's kappa)."""


def per_label_f1(y_true, y_pred, labels):
    raise NotImplementedError


def flag_precision(verified_flags):
    raise NotImplementedError


def cohen_kappa(a, b):
    raise NotImplementedError
