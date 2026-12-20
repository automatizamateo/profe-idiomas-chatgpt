# Mantenimiento

## Actualizar el cuaderno (una vez por unidad terminada)

Al final de cada clase, el profesor escribe un bloque titulado **CUADERNO DE CLASE**. Ese bloque es la versión buena. El archivo 5 del proyecto es una copia de seguridad que conviene poner al día de vez en cuando: así, aunque ChatGPT no encuentre los chats antiguos, el profesor sabe por dónde va.

1. Entra en el chat de la **última clase** y copia el bloque **CUADERNO DE CLASE** del final.
2. Abre `5_CUADERNO.md` en el ordenador, borra todo y pega el bloque. Guarda.
3. En el proyecto, en **Archivos**, **borra** el `5_CUADERNO.md` viejo. Hay que borrarlo primero porque el límite es de 5 archivos.
4. Sube el nuevo.

**Cuándo:** cada vez que termina una unidad, o en cuanto el profesor se pierda.

## Problemas frecuentes

**No sabe por dónde va, o se equivoca de clase.**
Díselo tú: «Voy por la unidad 4, clase 3». Si pasa a menudo, actualiza el cuaderno.

**Dice que no encuentra la clase.**
Escribe en el chat el código, por ejemplo «clase U04-C3», y sigue por voz en ese mismo chat. Si pasa siempre con las mismas unidades, comprueba en **Archivos** que están los 5.

**Da una clase que no es del libro, o se inventa cosas.**
Pregúntale: «¿Esto está en el archivo de clases?». Si se repite, comprueba que las instrucciones están pegadas y que el chat se abrió **dentro del proyecto**.

**El acento no es el que debería.**
Ver [Si el acento no es el correcto](INSTALAR_EN_CHATGPT.md#si-el-acento-no-es-el-correcto).

**Las clases son demasiado largas para la voz.**
Dile: «Hazla más corta, de 10 minutos». Queda apuntado en el cuaderno.

**Quiere repetir una unidad entera.**
Dile «quiero repasar la unidad 3 desde el principio», o cambia en el cuaderno `próxima = U03-C1` y vuelve a subirlo.

## Borrar chats antiguos

Se pueden borrar sin perder el progreso, **siempre que antes** se haya copiado el último cuaderno al archivo 5. No borres el chat de la última clase.

## Cambiar las clases

Edita los archivos de `clases/`, ejecuta `python3 scripts/ensamblar.py && python3 scripts/verificar.py` y vuelve a subir el archivo que cambió, borrando antes el viejo. `ensamblar.py` no toca un `5_CUADERNO.md` que ya exista.
