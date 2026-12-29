import QtQuick 2.0
import calamares.slideshow 1.0

Presentation {
    id: presentation
    Rectangle { anchors.fill: parent; color: "#0f1224"; z: -1 }
    Timer {
        interval: 6000
        running: presentation.activatedInCalamares
        repeat: true
        onTriggered: presentation.goToNextSlide()
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#0f1224" }
        Column {
            anchors.centerIn: parent; spacing: 18; width: parent.width * 0.8
            Image { source: "logo.svg"; width: 96; height: 96; anchors.horizontalCenter: parent.horizontalCenter }
            Text { text: "Welcome to Thryvex OS"; color: "#ffffff"; font.pixelSize: 28; font.bold: true
                   width: parent.width; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap }
            Text { text: "A light, dark-first desktop built on Debian 13."; color: "#8d93b8"; font.pixelSize: 16
                   width: parent.width; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap }
        }
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#0f1224" }
        Column {
            anchors.centerIn: parent; spacing: 18; width: parent.width * 0.8
            Image { source: "logo.svg"; width: 96; height: 96; anchors.horizontalCenter: parent.horizontalCenter }
            Text { text: "Share without cables"; color: "#ffffff"; font.pixelSize: 28; font.bold: true
                   width: parent.width; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap }
            Text { text: "NexShare sends files to nearby devices over your own network."; color: "#8d93b8"; font.pixelSize: 16
                   width: parent.width; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap }
        }
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#0f1224" }
        Column {
            anchors.centerIn: parent; spacing: 18; width: parent.width * 0.8
            Image { source: "logo.svg"; width: 96; height: 96; anchors.horizontalCenter: parent.horizontalCenter }
            Text { text: "Security tools on demand"; color: "#ffffff"; font.pixelSize: 28; font.bold: true
                   width: parent.width; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap }
            Text { text: "Open CyberDeck and install only the tools you need."; color: "#8d93b8"; font.pixelSize: 16
                   width: parent.width; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap }
        }
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#0f1224" }
        Column {
            anchors.centerIn: parent; spacing: 18; width: parent.width * 0.8
            Image { source: "logo.svg"; width: 96; height: 96; anchors.horizontalCenter: parent.horizontalCenter }
            Text { text: "Stays up to date"; color: "#ffffff"; font.pixelSize: 28; font.bold: true
                   width: parent.width; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap }
            Text { text: "Debian security updates are applied automatically."; color: "#8d93b8"; font.pixelSize: 16
                   width: parent.width; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap }
        }
    }

    function onActivate() { presentation.currentSlide = 0 }
    function onLeave() { }
}
