#include "inputline.h"
#include <QWidget>

InputLine::InputLine(QWidget *parent, QString text) {
    layout = new QHBoxLayout();

    label = new QLabel(text);
    input = new QLineEdit();

    layout->addWidget(label);
    layout->addWidget(input);

    input->setMaximumWidth(100);
    input->setMaxLength(30);

    label->setFixedWidth(40);

    layout->addStretch();
    this->setLayout(layout);
}

QString InputLine::getInput() {
    return input->text();
}
