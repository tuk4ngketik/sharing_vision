$(document).ready(function(){
    $('.menu').click(function(){  
        var pg = $(this).attr('id')
        // $('a').each(function(e){ $(this).removeClass('active')});$(this).addClass('active') 
        // _openPage( pg )
    });
})

function _submitFrom(action, formData, objInput,  _showSweet, _clearForm ){   
  _clearErrs(objInput)  
   var btn_val =  $("input#submit").val(); 
    $.ajax({
        type: 'POST', 
        url: action, 
        data: formData,
        dataType: 'JSON',
        contentType: false,
        processData: false, 
        async: true,             
        beforeSend: function() {
         $("input#submit").val('Proses ...');
         $("input#submit").attr('disabled','disable'); 
        }, 
        complete: function() {
            $("input#submit").val(btn_val);
            $("input#submit").removeAttr('disabled'); 
        }, 
        success: function(data) {   
          console.log('data:', data)
         const res = data.status;
         if( res == true){   
            
            if( _showSweet ==  true ){
              showSweet( data.msg )
            }       

            if(_clearForm == true){
             $('form')[0].reset()  
            } 
            _clearErrs(objInput) 
         }    
         _showErrs(objInput, data.data)  
        } 
    });   
} 

function _showErrs(objInput, d){
  $(objInput).each(function(i){
    var k =  inputs[i]  
    $('.'+k).text('')
    if(d[k]){  
        $('.'+k).text(d[k][0])
    }
  })  
} 

function _clearErrs(objInput){
  $(objInput).each(function(i){
    var k =  inputs[i]  
    $('.'+k).text('') 
  })  
} 

function showSweet( msg ){
  Swal.fire({
    position: "top-end",
    icon: "success", 
    title: msg,
    showConfirmButton: false,
    timer: 3000
    });   
} 

function _openPage(_url){
        $.ajax({
        type: 'GET', 
        url: _url,   
        contentType: false,
        processData: false, 
        async: true, 
        beforeSend: function() { 
             $('#content').html('<p class="load" align=center class="m-5 p-5"><a href="#" class="btn btn-primary disabled"><i class="fas fa-circle-notch fa-spin"></i> Loading ...</a></p>') 
        }, 
        complete: function() { 
            $("p.load").hide(); 
        }, 
        success: function(data){ 
            $('#content').html(data) 
        }
    })
}