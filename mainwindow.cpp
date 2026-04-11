#include "mainwindow.h"
#include "inputline.h"
#include <QPushButton>
#include <QJsonDocument>
#include <QJsonObject>
#include <QDebug>
#include <QtNetwork/QNetworkAccessManager>
#include <QtNetwork/QNetworkReply>
#include <QLineEdit>
#include <QVBoxLayout>

MainWindow::MainWindow(QWidget *parent): QMainWindow(parent) {
    this->setFixedSize(QSize(500, 500));
    QWidget *central = new QWidget();
    QVBoxLayout *layout = new QVBoxLayout(central);
    QPushButton *btn = new QPushButton("Send");
    btn->setFixedSize(200, 200);

    QLabel *message = new QLabel;

    mgr = new QNetworkAccessManager(this);

    InputLine *nameInput = new InputLine(nullptr, "Name:");
    InputLine *dateInput = new InputLine(nullptr, "Date:");
    InputLine *authorInput = new InputLine(nullptr, "Author:");

    layout->addWidget(nameInput, 0, Qt::AlignCenter);
    layout->addWidget(dateInput, 0, Qt::AlignCenter);
    layout->addWidget(authorInput, 0, Qt::AlignCenter);
    layout->addWidget(btn, 0, Qt::AlignCenter);
    layout->addWidget(message, 0, Qt::AlignCenter);
    layout->addStretch();


    this->setCentralWidget(central);

    connect(btn, &QPushButton::clicked, [this, nameInput, dateInput, authorInput, message]() {

        QString name = nameInput->getInput();
        int date = (dateInput->getInput()).toInt();
        QString author = authorInput->getInput();
        if (name.isEmpty()) {
            message->setText("Name cannot be empty");
            return;
        }
        if (!date || date <= 0) {
            message->setText("Date should be an integer greater than 0");
            return;
        }
        if (author.isEmpty()) {
            message->setText("Author cannot be empty");
            return;
        }

        QNetworkRequest rqst(QUrl("http://127.0.0.1:8000/books/add-book"));
        rqst.setHeader(QNetworkRequest::ContentTypeHeader, "application/json");

        QJsonObject book {
            {"name", name},
            {"date", date},
            {"author", author}
        };

        QJsonDocument doc(book);

        QNetworkReply *reply = mgr->post(rqst, doc.toJson());
        connect(reply, &QNetworkReply::finished, [reply, message](){
            qDebug() << reply->error();
            if (reply->error() == QNetworkReply::NoError) {
                message->setText("Book successfully added!");
            }
            else {
                message->setText(reply->errorString());
            }
            reply->deleteLater();
        });

    });
}

MainWindow::~MainWindow()
{

}
