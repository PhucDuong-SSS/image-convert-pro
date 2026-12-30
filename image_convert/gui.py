from PySide6.QtWidgets import (QApplication,QWidget,QVBoxLayout,QHBoxLayout,QFormLayout,QPushButton,QListWidget,QLabel,QComboBox,QSpinBox,QLineEdit,QFileDialog,QProgressBar,QMessageBox)
from PySide6.QtCore import Qt,QThread,Signal
from PySide6.QtGui import QPixmap
from .core import Options,batch,collect,FORMATS
from pathlib import Path
class Worker(QThread):
    item=Signal(object); done=Signal(object); failed=Signal(str)
    def __init__(self,paths,out,options): super().__init__(); self.args=(paths,out,options)
    def run(self):
        try: self.done.emit(batch(*self.args,progress=self.item.emit))
        except Exception as e: self.failed.emit(str(e))
class Window(QWidget):
    def __init__(self):
        super().__init__(); self.setWindowTitle('Image Convert Pro'); self.resize(780,720); self.setAcceptDrops(True); self.paths=[]; self.worker=None
        layout=QVBoxLayout(self); layout.addWidget(QLabel('Image Convert Pro — Offline batch processing'))
        row=QHBoxLayout(); layout.addLayout(row)
        for name,fn in [('Add files',self.files),('Add folder',self.folder),('Clear',self.clear)]:
            b=QPushButton(name); b.clicked.connect(fn); row.addWidget(b)
        self.list=QListWidget(); layout.addWidget(self.list); self.preview=QLabel('Drop images or folders here'); self.preview.setAlignment(Qt.AlignmentFlag.AlignCenter); self.preview.setFixedHeight(150); layout.addWidget(self.preview); self.list.currentTextChanged.connect(self.show_preview)
        form=QFormLayout(); layout.addLayout(form); self.fmt=QComboBox(); self.fmt.addItems(list(FORMATS)); form.addRow('Format',self.fmt); self.mode=QComboBox(); self.mode.addItems(['fit','crop','stretch','pad']); form.addRow('Resize mode',self.mode)
        for attr,label,maximum,default,minimum in [('width','Width (0 = auto)',20000,0,0),('height','Height (0 = auto)',20000,0,0),('quality','Quality',100,85,1),('max_kb','Max KB (0 = unlimited)',100000,0,0),('workers','Workers',16,4,1)]:
            s=QSpinBox(); s.setRange(minimum,maximum); s.setValue(default); setattr(self,attr,s); form.addRow(label,s)
        self.prefix=QLineEdit(); form.addRow('Rename prefix',self.prefix); self.out=QLineEdit(str(Path.home()/'Pictures'/'converted')); b=QPushButton('Browse'); b.clicked.connect(self.output); r=QHBoxLayout(); r.addWidget(self.out); r.addWidget(b); form.addRow('Output folder',r)
        self.progress=QProgressBar(); layout.addWidget(self.progress); self.status=QLabel('Ready'); layout.addWidget(self.status); self.go=QPushButton('Convert all'); self.go.clicked.connect(self.start); layout.addWidget(self.go)
    def add(self,paths):
        if self.worker and self.worker.isRunning(): return
        self.paths=collect([*self.paths,*paths]); self.list.clear(); self.list.addItems([str(p) for p in self.paths]); self.status.setText(f'{len(self.paths)} images')
    def files(self): self.add(QFileDialog.getOpenFileNames(self,'Images','','Images (*.png *.jpg *.jpeg *.webp *.bmp *.tif *.tiff)')[0])
    def folder(self):
        p=QFileDialog.getExistingDirectory(self,'Input folder');
        if p: self.add([p])
    def output(self):
        p=QFileDialog.getExistingDirectory(self,'Output folder');
        if p: self.out.setText(p)
    def clear(self):
        if not self.worker or not self.worker.isRunning(): self.paths=[]; self.list.clear(); self.status.setText('Ready')
    def show_preview(self,p):
        pix=QPixmap(p); self.preview.setPixmap(pix.scaled(320,150,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation))
    def dragEnterEvent(self,e):
        if e.mimeData().hasUrls(): e.acceptProposedAction()
    def dropEvent(self,e): self.add([u.toLocalFile() for u in e.mimeData().urls() if u.isLocalFile()]); e.acceptProposedAction()
    def start(self):
        if not self.paths or not self.out.text().strip(): QMessageBox.warning(self,'Input','Select images and output folder'); return
        o=Options(self.fmt.currentText(),self.width.value(),self.height.value(),self.mode.currentText(),self.quality.value(),self.max_kb.value(),self.prefix.text(),self.workers.value())
        try: o.validate()
        except ValueError as e: QMessageBox.warning(self,'Settings',str(e)); return
        self.go.setEnabled(False); self.progress.setRange(0,len(self.paths)); self.progress.setValue(0); self.worker=Worker(list(self.paths),self.out.text(),o); self.worker.item.connect(self.tick); self.worker.done.connect(self.done); self.worker.failed.connect(self.fail); self.worker.finished.connect(lambda:self.go.setEnabled(True)); self.worker.start()
    def tick(self,r): self.progress.setValue(self.progress.value()+1); self.status.setText(r['error'] or Path(r['output']).name)
    def done(self,rs):
        errors=[r for r in rs if r['error']]; before=sum(r['before'] for r in rs); after=sum(r['after'] for r in rs); self.status.setText(f'{len(rs)-len(errors)} OK / {len(errors)} failed | {before/1024:.1f} → {after/1024:.1f} KB');
        if errors: QMessageBox.warning(self,'Some files failed','\n'.join(f"{r['source']}: {r['error']}" for r in errors[:10]))
    def fail(self,e): QMessageBox.critical(self,'Error',e)
    def closeEvent(self,e):
        if self.worker and self.worker.isRunning(): e.ignore(); QMessageBox.information(self,'Busy','Wait for conversion to finish.')
        else: e.accept()
def launch():
    app=QApplication([]); w=Window(); w.show(); return app.exec()
