#ifndef INPUTLINE_H
#define INPUTLINE_H

#include <QObject>
#include <QHBoxLayout>
#include <QLabel>
#include <QLineEdit>

class InputLine : public QWidget
{
public:
    InputLine(QWidget *parent = nullptr, QString text = "");
    QString getInput();
private:
    QHBoxLayout *layout;
    QLabel *label;
    QLineEdit *input;
};

#endif // INPUTLINE_H
