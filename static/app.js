$(document).ready(function(){ 
    $('.trash').click(function(){
      $('.modal-title').text('Hapus Artikel')
      var id = $(this).attr('id')
       _openModal('/trash/'+id)
    })
})

function _submitFrom(method, action, formData, objInput,  _showSweet, _clearForm, _redirect=null ){   
  _clearErrs(objInput)  
   var btn_val =  $("input#submit").val(); 
    $.ajax({ 
        type:method, 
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
            if( _redirect != null){ 
                  location.href = _redirect;  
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

// open modal
function _openModal(_url){
        $.ajax({
        type: 'GET', 
        url: _url,  
        // dataType: 'JSON',
        contentType: false,
        processData: false, 
        async: true, 
        beforeSend: function() {
            $('.modal-body').html('<p class="load" align=center><i class="fas fa-circle-notch fa-spin text-blue"></i></p>')
        }, 
        complete: function() { 
            $("p.load").hide(); 
        }, 
        success: function(data){ 
            $('.modal-body').html(data) 
        }
    })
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