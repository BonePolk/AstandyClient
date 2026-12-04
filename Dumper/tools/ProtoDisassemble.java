import com.github.unidbg.AndroidEmulator;
import com.github.unidbg.linux.android.AndroidEmulatorBuilder;
import java.nio.file.*;
import java.io.*;
public class ProtoDisassemble {
 public static void main(String[] args) throws Exception {
  try(AndroidEmulator emu = AndroidEmulatorBuilder.for64Bit().addBackendFactory(new com.github.unidbg.arm.backend.Unicorn2Factory(false)).setRootDir(new File(args[0], "rootfs")).build()) {
   for(String row: Files.readAllLines(Path.of(args[0], "ranges.tsv"))) {
    String[] p=row.split("\t"); long address=Long.parseLong(p[0],16);
    byte[] code=Files.readAllBytes(Path.of(args[0], p[0]+".bin"));
    try(PrintWriter out=new PrintWriter(Path.of(args[0],p[0]+".asm").toFile())) {
     for(var i: emu.disassemble(address,code,false,0)) out.printf("%x\t%s\t%s%n",i.getAddress(),i.getMnemonic(),i.getOpStr());
    }
   }
  }
 }
}
